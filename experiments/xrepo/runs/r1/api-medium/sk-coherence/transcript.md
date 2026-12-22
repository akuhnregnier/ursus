# api-medium / sk-coherence


**1. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/.claude/skills/ursus-coherence/SKILL.md"
}
````
<details><summary>result, 2923 chars</summary>

````
1	---
2	name: ursus-coherence
3	description: Review a code change against the spec nodes it touches. Use before pushing or merging a change that touches both code and a spec graph, or when asked whether a diff and its graph edits agree.
4	---
5	
6	# Is the change coherent with the spec?
7	
8	Mechanical checks (`ursus check --strict`, `ursus sync`) only see that code and graph changed together. This skill judges whether they agree. Read-only; report, do not edit.
9	
10	1. **Scope.** The diff (`git diff RANGE`) and the touched nodes: ids from the graph diff, the `Spec: ID...` trailers, and any ids named in the changed tests. With none, say so: a behaviour change with no node is a finding.
11	2. **Context.** `ursus context ID` for each touched node; `ursus affected ID` for every changed node: each listed node must have been reviewed and, where needed, updated in this change; an unreviewed reached node is a finding.
12	3. **Judge**, per touched node and for the diff as a whole:
13	    - `stale-node`: the code now does something the node contradicts or no longer states.
14	    - `missing-node`: a behaviour, decision or policy was added or changed with no node (a person's decision, not yours to invent: propose it via `ursus-author`).
15	    - `code-beyond-spec`: the code does more than the nodes allow.
16	    - `weak-verification`: the node's `verification` would pass without the change or with the behavior broken (a string grep, a file-exists check, a test filter or name that selects no test (list what it selects, e.g. `cargo test -- --list FILTER`, `playwright test --list -g T`), a renamed test). Judge each touched node's verification by reading what it runs against the code and, for a node the code change claims to implement, by the before/after check (docs `minimalism.md#2-executable-verification`): with the source files reverted to `HEAD^` and the new tests kept, the verification must fail; and by a mutation check for each property the node states (whole words, ordering, a bound, case rules): change the one line of new code that implements that property, run the verification (it must fail), restore; this is the only place verification quality is checked.
17	    - `unreviewed-affected`: a node listed by `ursus affected` that the change leaves stale or never looked at.
18	    - `unrelated-spec-edit`: a graph edit that does not correspond to the code change.
19	4. **Evidence only.** Keep a finding only if you confirmed it: a command you ran and its output, or 
... [423 more characters]
````
</details>

**2. Bash** 
````
git status --short && git log --oneline 2b30ea1~1..HEAD && git diff --stat 2b30ea1..HEAD && ls /opt/ursus/docs specgraph /work/handoff 2>&1
````
<details><summary>result, 1171 chars</summary>

````
7ba2312 Add item share management endpoints and notification email
287e395 Add item sharing storage and shared access to item endpoints
2b30ea1 Add spec graph for sharing items with other users
 .../versions/c7da77eb8a43_add_itemshare_table.py   |  34 ++
 backend/app/api/main.py                            |   3 +-
 backend/app/api/routes/item_shares.py              | 159 +++++++
 backend/app/api/routes/items.py                    |  98 ++--
 backend/app/crud.py                                |  92 +++-
 backend/app/email-templates/item_shared.html       |   1 +
 backend/app/models.py                              |  47 +-
 backend/app/utils.py                               |  21 +
 backend/tests/api/routes/test_item_shares.py       | 512 +++++++++++++++++++++
 backend/tests/api/routes/test_items_sharing.py     | 386 ++++++++++++++++
 packages/react-email/emails/item_shared.tsx        |  59 +++
 11 files changed, 1374 insertions(+), 38 deletions(-)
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
````
</details>

**3. Bash** 
````
cat specgraph/graph.json; for f in specgraph/nodes/*; do echo "=== $f"; cat "$f"; done; git log --format='--- %h %s%n%b' 2b30ea1..HEAD
````
<details><summary>result, 5433 chars</summary>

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

... [2933 more characters]
````
</details>

**4. Bash** 
````
git diff 2b30ea1..HEAD -- backend/app packages
````
<details><summary>result, 27999 chars</summary>

````
diff --git a/backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py b/backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
new file mode 100644
index 0000000..736b9ef
--- /dev/null
+++ b/backend/app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
@@ -0,0 +1,34 @@
+"""Add itemshare table
+
+Revision ID: c7da77eb8a43
+Revises: fe56fa70289e
+Create Date: 2026-12-22 12:01:36.288253
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'c7da77eb8a43'
+down_revision = 'fe56fa70289e'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    op.create_table('itemshare',
+    sa.Column('item_id', sa.Uuid(), nullable=False),
+    sa.Column('user_id', sa.Uuid(), nullable=False),
+    sa.Column('permission', sa.String(length=4), nullable=False),
+    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
+    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
+    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
+    sa.PrimaryKeyConstraint('item_id', 'user_id')
+    )
+    op.create_index(op.f('ix_itemshare_user_id'), 'itemshare', ['user_id'], unique=False)
+
+
+def downgrade():
+    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
+    op.drop_table('itemshare')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index a42e500..79b468f 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,6 @@
 from fastapi import APIRouter
 
-from app.api.routes import items, login, private, users, utils
+from app.api.routes import item_shares, items, login, private, users, utils
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -8,6 +8,7 @@ api_router.include_router(login.router)
 api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
+api_router.include_router(item_shares.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
new file mode 100644
index 0000000..e5b81fe
--- /dev/null
+++ b/backend/app/api/routes/item_shares.py
@@ -0,0 +1,159 @@
+import logging
+import uuid
+from typing import Any
+
+from fastapi import APIRouter, BackgroundTasks, HTTPException
+from sqlmodel import col, func, select
+
+from app import crud
+from app.api.deps import CurrentUser, SessionDep
+from app.core.config import setti
... [25499 more characters]
````
</details>

**5. Bash** 
````
ursus --help; cat /opt/ursus/docs/minimalism.md | sed -n '/[Ee]xecutable verification/,+40p'
````
<details><summary>result, 4910 chars</summary>

````
Validate, inspect and edit a spec graph (graph.json + nodes/)

Usage: ursus [OPTIONS] <COMMAND>

Commands:
  check     JSON Schemas + integrity checks. Exit 0 ok, 1 findings
  show      A node and its neighbours (links out and in)
  search    Case-insensitive substring search over id, title, text and metadata. Prints `ID<TAB>title`
  context   What an agent needs to implement a node: effective constraints, contains-ancestors, transitive dependencies
  affected  What to revisit after a change to a node: nodes it constrains (direct, inherited, layer), decisions it propagates, transitive dependents
  sync      Fail when a commit changes code (`--code` paths) without changing the spec graph or carrying a `Spec:` trailer
  new       Create a node (validated against the schema before writing) and index it
  link      Add a link: `ursus link FROM depends_on TO`
  unlink    Remove a link
  fmt       Canonical formatting of every file and refreshed index sha256 values. `--check` only reports
  pin       Set derived_from pins to the current source hashes (all nodes, or one)
  stats     Counts by node type and edge type
  lint      Minimalism/vetting heuristics: orphans, redundant depends_on, near-duplicates, stale pins
  help      Print this message or the help of the given subcommand(s)

Options:
  -g, --graph <GRAPH>  Directory holding graph.json, or a repo root holding specgraph/ [default: .]
  -h, --help           Print help
  -V, --version        Print version
## 2. Executable verification

Prefer a command, HTTP check or test name over prose. A node that cannot be verified is a wish. *Enforced:* a verification must exist. *Heuristic:* that it is runnable (`kind: command` and `http` are structured; `manual` and `observation` are the escape hatches).

**A verification must not be weak.** It has to fail when the behavior is broken or gone. Nothing in the tooling checks this; reviewers (people and agents, see the `ursus-review` and `ursus-coherence` skills) do. Weak means:

- it greps for a string, counts matches or tests that a file exists, which proves text is present and not that the behavior works;
- its test filter or name selects no test and still exits 0 (a renamed test, a regex special character such as `+`, a runner that treats zero tests as a pass), or it names a test that no longer exists. Check by listing what it selects (`cargo test -- --list FILTER`, `playwright test --list -g T`); a filter that selects the test asserting the outcome is not weak for 
... [2410 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes && for f in */*.json; do echo "=== $f"; jq -c . $f; done; cd /work/full-stack-fastapi-template; git diff --stat 2b30ea1..HEAD -- specgraph
````
<details><summary>result, 23392 chars</summary>

````
=== behaviors/DATA-01.json
{"id":"DATA-01","type":"behavior","title":"Migration adds the share table and is reversible","expectation":"When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.","constraints":["One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.","The migration only creates and drops itemshare; existing tables and rows are not altered."],"verification":"cd backend && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')\" && alembic downgrade fe56fa70289e && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')\" && alembic upgrade head && alembic check","links":{"depends_on":["DM-SHARE"]}}
=== behaviors/DATA-02.json
{"id":"DATA-02","type":"behavior","title":"Shares disappear with the item or either account","expectation":"When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.","constraints":["Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.","Deactivating an account (is_active=false) removes nothing."],"verification":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_shares_removed_with_item tests/api/routes/test_items_sharing.py::test_shares_removed_with_owner_account tests/api/routes/test_items_sharing.py::test_shares_removed_with_recipient_account  # each deletes through the API (users: both /users/me and /users/{id} across the two account tests), gets 200 and finds no ItemShare rows; recipient test also finds the item still there","links":{"depends_on":["DM-SHARE"]}}
=== behaviors/ITEM-01.json
{"id":"ITEM-01","type":"behavior","title":"Shared users can read the item","expectation":"When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.","verification":"cd backend && pytest tests/api/routes/test_items_sharing.py::test_read_item_shared_view tests/api/routes/test_items_sharing.py::test_read_item_shared_edit  # shares inserted directly as ItemShare rows; asserts 200, access view/edit; the existing test_read_item_not_enough_permissions covers the stranger","links":{"depe
... [20892 more characters]
````
</details>

**7. Bash** 
````
cat backend/tests/api/routes/test_items_sharing.py
````
<details><summary>result, 13408 chars</summary>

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
... [10908 more characters]
````
</details>

**8. Bash** 
````
cat backend/tests/api/routes/test_item_shares.py; ursus check --strict; ursus sync --help
````
<details><summary>result, 17571 chars</summary>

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
... [15071 more characters]
````
</details>

**9. Bash** 
````
ursus sync --code backend/app --code packages 2b30ea1..HEAD; echo "sync=$?"; for i in DM-SHARE MANAGE-01 MAIL-01 ITEM-04; do echo "## $i"; ursus context $i | head -30 | cut -c1-120; done; cd backend; which ty bun; grep -n "created_at" app/models.py; python -c "
from app.models import ItemShare as S, Item
for t in (S,Item): c=t.__table__.c.created_at; print(t.__name__,c.type,c.type.timezone,c.nullable)"
````
<details><summary>result, 7325 chars</summary>

````
ok: 0 of 2 change(s) break the spec/code rule
sync=0
## DM-SHARE
# DM-SHARE [data_model]: ItemShare table

{
  "statement": "New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK
  "constraints": [
    "Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relati
    "The row does not record who created the share; `either person` in the request means the item's owner and the recipi
  ],
  "verification": [
    {
      "kind": "command",
      "command": "alembic upgrade head && alembic check && python -c \"from app.models import ItemShare as S; t=S.__tabl
      "cwd": "backend"
    }
  ],
  "metadata": {
    "rationale": "Composite primary key enforces one share per person in the database. A plain varchar avoids a PostgreS
    "rejected_alternatives": [
      {
        "title": "Postgres enum for permission",
        "reason": "Autogenerated downgrade leaves the type behind, breaking a later re-upgrade."
      }
    ]
  }
}

## Effective constraints (4)
- own: Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A rela
- own: The row does not record who created the share; `either person` in the request means the item's owner and the reci
- POL-BACKEND (Backend conventions for the sharing work) [inherited]: All API paths are below /api/v1. Follow the existi
## MANAGE-01
# MANAGE-01 [behavior]: Owner shares an item by email

{
  "expectation": "When the owner or a superuser sends POST /items/{id}/shares with `email` and `permission` for an activ
  "verification": "cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_it
  "constraints": [
    "Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response model 
    "Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).",
    "Routes go in a new module app/api/routes/item_shares.py (router prefix /items, tags ['items']), registered in app/a
    "A superuser may create a share for any non-owner, including themselves."
  ]
}

## Effective constraints (7)
- own: Request model ItemShareCreate: email EmailStr (max 255), permission SharePermission, both required. Response mode
- own: Decision: the recipient is found with crud.get_user_by_email (exact match, as login does).
- own: Routes go in a new module app/api/routes/item_shares
... [4825 more characters]
````
</details>

**10. Bash** 
````
(pytest -q 2>&1 | tail -5); mypy app | tail -3; ty check app 2>&1 | tail -3; ruff check app; ruff format app --check; echo "== DATA-01"; alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check; echo "DATA-01=$?"; python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==['item_id','user_id']; assert all(f.ondelete=='CASCADE' for f in t.foreign_keys) and len(t.foreign_keys)==2"; echo "DM=$?"; git status --short
````
<details><summary>result, 5875 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
103 passed, 140 warnings in 65.22s (0:01:05)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
== DATA-01
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: 
... [3375 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/mut.py <<'EOF'
import json,subprocess,pathlib,glob,sys
root=pathlib.Path('/work/full-stack-fastapi-template')
nodes={p.stem:json.load(open(p)) for p in (root/'specgraph/nodes').glob('*/*.json')}
def verify(n):
    v=nodes[n]['verification']
    cmd=v.split('  #')[0] if isinstance(v,str) else 'cd backend && '+v[0]['command']
    r=subprocess.run(cmd,shell=True,cwd=root,capture_output=True,text=True)
    return r.returncode,(r.stdout.strip().splitlines() or ['?'])[-1]
S='backend/app/api/routes/item_shares.py';I='backend/app/api/routes/items.py';C='backend/app/crud.py';U='backend/app/utils.py';M='backend/app/models.py'
muts=[
('ITEM-05','tie-break id desc','I',I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.created_at).desc()'),
('ITEM-05','default limit 100','L',I,'limit: int = 100,','limit: int = 1000,'),
('ITEM-05','newest first','O',I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.id).desc()'),
('ITEM-04','one share query per page','Q',I,'accesses = crud.get_item_accesses(session=session, user=current_user, items=items)','accesses = {i.id: a for i in items if (a := crud.get_item_access(session=session, user=current_user, item=i))}'),
('ITEM-06','exclude own','x',I,'filters = [is_shared_with_me, ~is_own]','filters = [is_shared_with_me]'),
('ITEM-07','newest first across both','x',I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.id).desc()'),
('ITEM-02','view cannot edit','x',I,'(ItemAccess.owner, ItemAccess.edit)','(ItemAccess.owner, ItemAccess.edit, ItemAccess.view)'),
('ITEM-03','only owner deletes','x',I,'if access != ItemAccess.owner:','if access is None:'),
('MANAGE-01','superuser self-share','x',S,'if recipient.id == item.owner_id:','if recipient.id in (item.owner_id, current_user.id):'),
('MANAGE-02','concurrent insert safe','x',C,'    while True:\n        inserted =','    if session.get(ItemShare, (item_id, user_id)) is None:\n        session.add(ItemShare(item_id=item_id, user_id=user_id, permission=permission))\n        session.commit()\n        return True\n    while True:\n        inserted ='),
('MANAGE-03','user check before owner check','x',S,'    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail="User not found")\n    if recipient.id == item.owner_id:\n        raise HTTPException(\n            status_code=400, detail="Cannot share an item with its owner"\n        )\n','    if recipient and recipient.id == item.owner_id:\n        raise HTTPException(\n            status_code=400, detail="Cannot share an item with its owner"\n        )\n    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail="User not found")\n'),
('MANAGE-04','default limit 100','x',S,'limit: int = 100,','limit: int = 1000,'),
('MANAGE-04','tie-break user_id','x',S,', col(ItemShare.user_id))\n        .offset',')\n        .offset'),
('MANAGE-05','404 missing share','x',S,'status_cod
... [1429 more characters]
````
<details><summary>result, 2744 chars</summary>

````
BASELINE {'DOM-ACCESS': 0, 'DEC-MAIL': 0, 'ITEM-05': 0, 'MAIL-01': 0, 'ITEM-04': 0, 'MANAGE-04': 0, 'MAIL-02': 0, 'MANAGE-03': 0, 'MANAGE-05': 0, 'MANAGE-01': 0, 'ITEM-02': 0, 'ITEM-01': 0, 'MANAGE-02': 0, 'ITEM-07': 0, 'ITEM-06': 0, 'MANAGE-07': 0, 'DATA-02': 0, 'MANAGE-06': 0, 'ITEM-03': 0}
ITEM-05 tie-break id desc SURVIVES ======================== 2 passed, 8 warnings in 2.53s =========================
ITEM-05 default limit 100 SURVIVES ======================== 2 passed, 8 warnings in 1.55s =========================
ITEM-05 newest first SURVIVES ======================== 2 passed, 8 warnings in 1.43s =========================
ITEM-04 one share query per page SURVIVES ======================== 1 passed, 7 warnings in 3.59s =========================
ITEM-06 exclude own caught ======================== 1 failed, 6 warnings in 1.74s =========================
ITEM-07 newest first across both caught ======================== 2 failed, 8 warnings in 2.19s =========================
ITEM-02 view cannot edit caught =================== 1 failed, 1 passed, 8 warnings in 1.79s ====================
ITEM-03 only owner deletes caught ======================== 2 failed, 8 warnings in 2.25s =========================
MANAGE-01 superuser self-share caught =================== 1 failed, 6 passed, 19 warnings in 6.83s ===================
MANAGE-02 concurrent insert safe SURVIVES ======================== 1 passed, 6 warnings in 1.66s =========================
MANAGE-03 user check before owner check SURVIVES ======================== 3 passed, 11 warnings in 5.85s ========================
MANAGE-04 default limit 100 SURVIVES ======================== 2 passed, 8 warnings in 4.83s =========================
MANAGE-04 tie-break user_id SURVIVES ======================== 2 passed, 8 warnings in 4.17s =========================
MANAGE-05 404 missing share caught =================== 1 failed, 1 passed, 9 warnings in 3.91s ====================
MANAGE-06 own share removable caught ======================== 2 failed, 8 warnings in 3.55s =========================
MANAGE-07 only own share caught =================== 1 failed, 1 passed, 8 warnings in 3.24s ====================
MAIL-01 first share only caught =================== 2 failed, 1 passed, 10 warnings in 6.16s ===================
MAIL-01 subject whitespace collapse caught =================== 1 failed, 2 passed, 10 warnings in 5.04s ===================
MAIL-01 title escaped caught =================== 1 failed, 2 passed, 10 warnings in 5.40s =
... [244 more characters]
````
</details>

**12. Bash** 
````
cat >> /tmp/mut.py <<'EOF'
EOF
python - <<'EOF'
import pathlib,subprocess
def run(f,old,new,tests,label):
    p=pathlib.Path(f);o=p.read_text();assert old in o
    try:
        p.write_text(o.replace(old,new))
        r=subprocess.run(f'cd backend && pytest -q -p no:warnings {tests}',shell=True,capture_output=True,text=True)
        print(label,r.returncode,[l for l in r.stdout.splitlines() if l.startswith('FAILED') or 'passed' in l or 'failed' in l][-4:])
    finally:p.write_text(o)
S='backend/app/api/routes/item_shares.py';I='backend/app/api/routes/items.py';C='backend/app/crud.py'
T='tests/api/routes/test_items_sharing.py';H='tests/api/routes/test_item_shares.py'
both=f'{T} {H}'
run(I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.created_at).desc()',both,'tie-break, full files')
run(I,'col(Item.created_at).desc(), col(Item.id).desc()','col(Item.created_at).asc(), col(Item.id).desc()',f'{T}::test_list_items_default_excludes_shared {T}::test_list_items_default_superuser_sees_all','ITEM-05 oldest first')
run(I,'accesses = crud.get_item_accesses(session=session, user=current_user, items=items)','accesses = {i.id: a for i in items if (a := crud.get_item_access(session=session, user=current_user, item=i))}',f'{T}::test_list_items_loads_shares_in_one_query','N+1 vs unlisted test')
run(C,'    while True:\n        inserted =','    if session.get(ItemShare, (item_id, user_id)) is None:\n        session.add(ItemShare(item_id=item_id, user_id=user_id, permission=permission))\n        session.commit()\n        return True\n    while True:\n        inserted =',f'{H}::test_concurrent_first_shares_insert_once','naive insert vs unlisted test')
run(S,', col(ItemShare.user_id))\n        .offset',', col(ItemShare.user_id).desc())\n        .offset',f'{H}::test_read_shares {H}::test_read_shares_paging','MANAGE-04 user_id desc')
EOF
# DATA-02 cascade mutations
MIG=$(ls backend/app/alembic/versions/c7da77eb8a43_*.py)
T=tests/api/routes/test_items_sharing.py
for col in item_id user_id; do
  (cd backend && alembic downgrade fe56fa70289e >/dev/null 2>&1)
  sed -i "/\['$col'\]/s/, ondelete='CASCADE'//" $MIG
  (cd backend && alembic upgrade head >/dev/null 2>&1; echo "no cascade $col"; pytest -q -p no:warnings $T::test_shares_removed_with_item $T::test_shares_removed_with_owner_account $T::test_shares_removed_with_recipient_account 2>&1 | tail -1; alembic downgrade fe56fa70289e >/dev/null 2>&1)
  git checkout -q $MIG
  (cd backend && alembic upgrade head >/dev/null 2>&1)
done
# before/after against base
(cd backend && alembic downgrade fe56fa70289e >/dev/null 2>&1)
git checkout -q 2b30ea1 -- backend/app && rm -f $MIG backend/app/api/routes/item_shares.py backend/app/email-templates/item_shared.html
(cd backend; for f in test_items_sharing test_item_shares; do pytest -q -p no:warnings tests/api/routes/$f.py 2>&1 | tail -3; done)
git checkout -q HEAD -- backend/app && (cd backend && alembic upgrade head >/dev/null 2>&1 && alembic current 2>&1 | tail -1; alemb
... [188 more characters]
````
<details><summary>result, 1347 chars</summary>

````
tie-break, full files 1 ['FAILED tests/api/routes/test_items_sharing.py::test_list_items_scope_all[False]', 'FAILED tests/api/routes/test_items_sharing.py::test_list_items_scope_all[True]', 'FAILED tests/api/routes/test_items_sharing.py::test_list_items_default_orders_ties_by_id', '3 failed, 42 passed in 43.30s']
ITEM-05 oldest first 0 ['2 passed in 1.75s']
N+1 vs unlisted test 1 ['FAILED tests/api/routes/test_items_sharing.py::test_list_items_loads_shares_in_one_query', '1 failed in 1.20s']
naive insert vs unlisted test 1 ['FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once', '1 failed in 0.84s']
MANAGE-04 user_id desc 1 ['FAILED tests/api/routes/test_item_shares.py::test_read_shares_paging - Assert...', '1 failed, 1 passed in 2.44s']
no cascade item_id
3 failed, 2 passed, 1 error in 6.90s
no cascade user_id
2 failed, 3 passed in 6.98s
ERROR tests/api/routes/test_items_sharing.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.10s
ERROR tests/api/routes/test_item_shares.py
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.15s
c7da77eb8a43 (head)
No new upgrade operations detected.
biome.json
emails
package.json
tsconfig.json
ui
9:    "export": "email export --outDir ../../backend/app/email-templates"
0
````
</details>

**13. Bash** 
````
sed -i 's/col(Item.created_at).desc(), col(Item.id).desc()/col(Item.created_at).asc(), col(Item.id).desc()/' backend/app/api/routes/items.py && (cd backend && pytest -q -p no:warnings 2>&1 | tail -5); git checkout -q backend/app/api/routes/items.py
D=/work/handoff/emailcheck; mkdir -p $D/packages $D/frontend $D/backend/app/email-templates && cp package.json bun.lock $D/ && cp -r packages/react-email $D/packages/ && cp frontend/package.json $D/frontend/ && (cd $D && bun install --frozen-lockfile 2>&1 | tail -3; bun run --cwd packages/react-email export 2>&1 | tail -5; diff <(cat backend/app/email-templates/item_shared.html) /work/full-stack-fastapi-template/backend/app/email-templates/item_shared.html >/dev/null && echo TEMPLATE_SAME || echo TEMPLATE_DIFF); rm -rf $D; git status --short
````
<details><summary>result, 560 chars</summary>

````
=========================== short test summary info ============================
FAILED tests/api/routes/test_items_sharing.py::test_list_items_scope_shared
FAILED tests/api/routes/test_items_sharing.py::test_list_items_scope_all[False]
FAILED tests/api/routes/test_items_sharing.py::test_list_items_scope_all[True]
3 failed, 100 passed in 69.50s (0:01:09)
bun install v1.4.4 (38afee6c8)

437 packages installed [2.54s]
├── item_shared.html
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
TEMPLATE_SAME
````
</details>

**14. Bash** 
````
python - <<'EOF'
import pathlib,subprocess
def run(f,old,new,cmd,label):
    p=pathlib.Path(f);o=p.read_text();assert old in o,label
    try:
        p.write_text(o.replace(old,new,1))
        r=subprocess.run(f'cd backend && {cmd}',shell=True,capture_output=True,text=True)
        print(label,r.returncode,(r.stdout.strip().splitlines() or ['?'])[-1])
    finally:p.write_text(o)
S='backend/app/api/routes/item_shares.py';I='backend/app/api/routes/items.py';M='backend/app/models.py'
H='tests/api/routes/test_item_shares.py';T='tests/api/routes/test_items_sharing.py';q='pytest -q -p no:warnings '
run(I,'    if not access:\n','    if access != ItemAccess.owner:\n',q+f'{T}::test_read_item_shared_view {T}::test_read_item_shared_edit','ITEM-01')
run(S,'    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail="User not found")\n    if recipient.id == item.owner_id:','    if recipient and recipient.id == item.owner_id:\n        raise HTTPException(status_code=400, detail="Cannot share an item with its owner")\n    if not recipient or not recipient.is_active:\n        raise HTTPException(status_code=404, detail="User not found")\n    if recipient.id == item.owner_id:',q+H,'MANAGE-03 order, whole file')
dm='alembic check >/dev/null 2>&1 && python -c "from app.models import ItemShare as S; t=S.__table__; assert [c.name for c in t.primary_key]==[\'item_id\',\'user_id\']"'
run(M,'primary_key=True, index=True,','primary_key=True,',dm,'DM index')
run(M,'String(4)','String(8)',dm,'DM varchar(4)')
EOF
git status --short; cd backend && alembic current 2>&1 | tail -1
````
<details><summary>result, 132 chars</summary>

````
ITEM-01 1 2 failed in 2.24s
MANAGE-03 order, whole file 0 26 passed in 32.10s
DM index 255 ?
DM varchar(4) 255 ?
c7da77eb8a43 (head)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log: coherence review of 2b30ea1..7ba2312

- **Verdict rule (major).** Tried: give the verdict for a change whose code matches the nodes but whose node verifications are weak. The skill lists `weak-verification` as a finding and says to block only on `incoherent`, but not which findings make a change incoherent. Wanted: a rule per finding kind. Did: chose `coherent` with non-blocking findings and said so.
- **Before/after base (minor).** The skill says revert sources to `HEAD^`; the change is two commits. Used the range base 2b30ea1.
- **Before/after signal (minor).** Both new test files fail at collection on the old code (they import `ItemShare`), so the check says nothing about any single node. Relied on mutation checks.
- **`ursus affected` step (minor).** It is defined for changed nodes; this range changes no node, so the step had nothing to run on. The skill could say what to do then.
EOF
grep -n "order_by\|limit: int\|get_item_accesses(\|def read_items" app 2>/dev/null; cd backend; grep -n "col(Item.created_at).desc\|limit: int\|get_item_accesses(" app/api/routes/items.py; grep -n "if not recipient\|recipient.id == item.owner_id\|limit: int\|session.get(ItemShare\|set_item_share(" app/api/routes/item_shares.py; grep -n "def set_item_share\|while True\|def get_item_accesses" app/crud.py; git -C .. status --short
````
<details><summary>result, 465 chars</summary>

````
33:    limit: int = 100,
61:        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
67:    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
71:    if not recipient or not recipient.is_active:
73:    if recipient.id == item.owner_id:
90:    is_new = crud.set_item_share(
112:    limit: int = 100,
154:    share = session.get(ItemShare, (id, user_id))
98:def get_item_accesses(
121:def set_item_share(
151:    while True:
````
</details>

**16. Bash** 
````
rm -f /tmp/mut.py; git -C /work/full-stack-fastapi-template status --short; git -C /work/full-stack-fastapi-template log --oneline -1
````
<details><summary>result, 66 chars</summary>

````
7ba2312 Add item share management endpoints and notification email
````
</details>

**Verdict: coherent.** I found no place where the code contradicts a node, but five node verifications still pass when a property they cover is broken. The skill doesn't say whether that makes a change incoherent; I treated these findings as non-blocking.

**Scope:** commits `287e395` and `7ba2312`, reviewed as one change. The graph is unchanged in this range, so the touched nodes come from the `Spec:` trailers: DM-SHARE, DATA-01/02, ITEM-01 to 07, MANAGE-01 to 07 and MAIL-01/02. With no changed nodes, there was nothing to run `ursus affected` on.

**Checks on the unchanged code, all passing:**
- `pytest` (103 passed), `mypy`, `ty`, `ruff check` and `ruff format --check`
- the DATA-01 and DM-SHARE commands, and every node's test selection
- `ursus check --strict` and `ursus sync`
- a fresh export of the email template, which is identical to the committed HTML

## Findings

All are `weak-verification`. In each case I broke the code, ran the node's verification, saw it pass, and restored the code. Paths are under `backend/`.

| Node | Code | What I broke | Evidence |
|---|---|---|---|
| ITEM-05 | `app/api/routes/items.py:61`, `:33` | Listed oldest first; removed the `id desc` tie-break; changed the default limit to 1000 | All three pass the node's two tests. With oldest-first, the full suite fails only three `scope` tests, so **nothing checks newest-first for the listing without `scope`**. |
| ITEM-04 | `app/api/routes/items.py:67` | Loaded shares one item at a time | `test_item_access_field` passes. `test_list_items_loads_shares_in_one_query` catches it but isn't in the verification. |
| MANAGE-02 | `app/crud.py:151` | Replaced the race-safe insert with check-then-insert | `test_create_share_again_updates_permission` passes. `test_concurrent_first_shares_insert_once` catches it but isn't listed. |
| MANAGE-03 | `app/api/routes/item_shares.py:71-73` | Checked for the owner before checking the user exists and is active | All of `test_item_shares.py` passes (26 tests). No test covers a superuser naming a deactivated owner, which should give 404 and would give 400. |
| MANAGE-04 | `app/api/routes/item_shares.py:112` | Changed the default limit to 1000 | `test_read_shares` and `test_read_shares_paging` pass. |

**Suggested fixes, for a person to decide:**
- **ITEM-05:** add a test for default-listing order, and list it with `test_list_items_default_orders_ties_by_id` in the verification.
- **ITEM-04 and MANAGE-02:** add the existing tests named above to their verifications.
- **MANAGE-03:** add the deactivated-owner case.
- **Default limits:** add a test with more than 100 rows, or accept the gap.

## Questions (not findings)
- **Deletion during sharing:** the second commit message says that if the item or recipient is deleted between the checks and the insert, the request returns 500. No node says what should happen. I didn't reproduce it.
- **Second access function:** DEC-ACCESS names `get_item_access` as the one place access is decided, but lists use `get_item_accesses`. Both apply the same rule through `_item_access`, and ITEM-04 requires the single query. You could name the list function in DEC-ACCESS.

## Limits of this review
- **Before/after check:** on the old code, both new test files fail at import. That is a failure as required, but it says nothing about individual nodes.
- **Mutation checks:** they covered selected properties, not every property of every node.

The repository is as I found it, and the database is back at the current migration head after some temporary downgrades. The work log is in `/work/handoff/worklog.md`.
