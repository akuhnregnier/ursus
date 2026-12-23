# 3 / s2


**1. Bash** 
````
cd /work/full-stack-feature 2>/dev/null; cd /work/full-stack-fastapi-template; git status --short; git log --oneline | head; ls . specgraph backend .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 777 chars</summary>

````
Exit code 1
2b987e5 Add item history and stop showing other people's email addresses
c7c2a96 Initial commit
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

specgraph:
graph.json
nodes
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 11571 chars</summary>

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
    - **Two nodes contradict each other, or a node contradicts what the code can do:** same. Never leave the graph stating something you know is false.
    - **An internal detail nobody else has to know:** just decide.
4. **Verify.** Run every `command` in the `verification` of the nodes and of the rules in the brief; each entry of `asserts` needs a test that covers it, so write those that are missing. Done when all pass **and each one would fail if the behavior were broken**; what counts as weak: docs `minimalism.md#2-executable-verification`. For every verification you wrote or extended, before committing:
    - put the source back to the base revision, keep the new tests, see it fail, restore. A failure because the code does not exist yet (an import error) shows nothing: rely on the next check;
    - for each property the node states (an order, a bound, a refusal), change the line that implements it, see a test fail for that reason, restore. Do not skip the plain ones: a stated number (write it out in the test, never import it from the code), and whom or wha
... [9071 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/graph.json; ls specgraph/nodes; cat hooks/* 2>/dev/null | head -50; ls -a . hooks; cat .pre-commit-config.yaml; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 22430 chars</summary>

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

... [19930 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; find app tests -name '*.py' | xargs wc -l; cat app/models.py app/api/main.py app/api/deps.py app/api/routes/items.py app/crud.py pyproject.toml; ls app/alembic/versions scripts
````
<details><summary>result, 26400 chars</summary>

````
   266 app/crud.py
    57 app/api/deps.py
   123 app/api/routes/login.py
   242 app/api/routes/users.py
   158 app/api/routes/item_shares.py
    31 app/api/routes/utils.py
     0 app/api/routes/__init__.py
   182 app/api/routes/items.py
    38 app/api/routes/private.py
    15 app/api/main.py
     0 app/api/__init__.py
    23 app/initial_data.py
    31 app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
    41 app/alembic/versions/4f201ece2e4a_add_itemevent_table.py
    37 app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    54 app/alembic/versions/e2412789c190_initialize_models.py
    69 app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    34 app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
    90 app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    86 app/alembic/env.py
    36 app/main.py
   146 app/utils.py
     0 app/__init__.py
    91 app/core/config.py
     0 app/core/__init__.py
    33 app/core/db.py
    36 app/core/security.py
   225 app/models.py
    26 tests/api/routes/test_private.py
   191 tests/api/routes/test_login.py
   513 tests/api/routes/test_item_shares.py
   524 tests/api/routes/test_users.py
   346 tests/api/routes/test_item_history.py
    71 tests/api/routes/test_names.py
     0 tests/api/routes/__init__.py
   386 tests/api/routes/test_items_sharing.py
   164 tests/api/routes/test_items.py
    57 tests/api/test_api_rules.py
     0 tests/api/__init__.py
     0 tests/scripts/__init__.py
    26 tests/utils/utils.py
    49 tests/utils/user.py
     0 tests/utils/__init__.py
    16 tests/utils/item.py
   130 tests/crud/test_user.py
     0 tests/crud/__init__.py
     0 tests/__init__.py
    42 tests/conftest.py
  4685 total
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
    ful
... [23900 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context SHARE --subtree
````
<details><summary>result, 2139 chars</summary>

````
<persisted-output>
Output too large (32.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/6560f70e-e6e3-4489-8196-46969ea27b74/tool-results/bf3jpr2ll.txt

Preview (first 2KB):
# SHARE [feature]: Share items with other users

{
  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
Within: APP
Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)

# SHARE-DATA [feature]: Share storage

{
  "description": "The share table, its migration and its lifetime."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
Within: SHARE, APP (2 hops)
Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)

# SHARE-ITEMS [feature]: Item endpoints for shared users

{
  "description": "What the existing /items endpoints do once items can be shared."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
Within: SHARE, APP (2 hops)
Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

# SHARE-MANAGE [feature]: Share management endpoints

{
  "description": "Endpoints under /items/{id}/shares."
}

Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
Within: SHARE, APP (2 hops)
...
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/routes/private.py; cat tests/api/test_api_rules.py tests/api/routes/test_names.py tests/conftest.py tests/utils/*.py; sed -n 1,140p tests/api/routes/test_item_history.py; cat app/alembic/versions/4f201*.py
````
<details><summary>result, 28136 chars</summary>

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
... [25636 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/6560f70e-e6e3-4489-8196-46969ea27b74/tool-results/bf3jpr2ll.txt",
 "allow_large": true
}
````
<details><summary>result, 35773 chars</summary>

````
1	# SHARE [feature]: Share items with other users
2	
3	{
4	  "description": "Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1."
5	}
6	
7	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
8	Within: APP
9	Contains: SHARE-DATA (Share storage), SHARE-ITEMS (Item endpoints for shared users), SHARE-MAIL (Share notification email), SHARE-MANAGE (Share management endpoints)
10	
11	# SHARE-DATA [feature]: Share storage
12	
13	{
14	  "description": "The share table, its migration and its lifetime."
15	}
16	
17	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
18	Within: SHARE, APP (2 hops)
19	Contains: DATA-01 (Migration adds the share table and is reversible), DATA-02 (Shares disappear with the item or either account), DM-SHARE (ItemShare table)
20	
21	# SHARE-ITEMS [feature]: Item endpoints for shared users
22	
23	{
24	  "description": "What the existing /items endpoints do once items can be shared."
25	}
26	
27	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
28	Within: SHARE, APP (2 hops)
29	Contains: ITEM-01 (Shared users can read the item), ITEM-02 (Edit permission allows changing the item), ITEM-03 (Shared users cannot delete the item), ITEM-04 (Every returned item says what the caller may do), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)
30	
31	# SHARE-MANAGE [feature]: Share management endpoints
32	
33	{
34	  "description": "Endpoints under /items/{id}/shares."
35	}
36	
37	Rules: POL-BACKEND [inherited], DOM-ACCESS [inherited], DEC-ACCESS [direct], POL-NAMES [inherited], POL-NEW-API [inherited], DEC-HISTORY [inherited]
38	Within: SHARE, APP (2 hops)
39	Contains: MANAGE-01 (Owner shares an item by email), MANAGE-02 (Sharing again changes the permission), MANAGE-03 (Sharing with the owner or an unknown person is refused), MANAGE-04 (List an item's shares), MANAGE-05 (Owner ends a share), MANAGE-06 (Recipients can remove themselves), MANAGE-07 (Others cannot manage shares)
40	
41	# SHARE-MAIL [feature]: Share notification email
42	
43	{
44	  "description": "The email a person gets when an item is first shared with them."
45	}
46	
47	
... [33273 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context APP | head -80; cd specgraph/nodes; cat features/APP.json features/HIST.json policies/*.json decisions/*.json domain/*.json
````
<details><summary>result, 15353 chars</summary>

````
# APP [feature]: Items

{
  "description": "Everything people do with items: sharing them and seeing what happened to them. Backend only (backend/); all paths are below /api/v1."
}

Rules: POL-BACKEND [direct], DOM-ACCESS [direct], POL-NAMES [direct], POL-NEW-API [direct], DEC-HISTORY [direct]
Contains: HIST (Item history), NAME-01 (The users API shows only one's own email address), SHARE (Share items with other users)

# Referenced nodes: rules and contracts are binding. Dependencies are other nodes these build on; the graph does not say whether the code has them (if not: --basis)

## POL-BACKEND [policy]: Backend conventions

{
  "severity": "hard",
  "statement": "All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers for any user). The `db` fixture is one session for the whole run: call db.expire_all() before re-reading rows that the API changed. Existing tests change only where a node changes the behaviour they assert. `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest && mypy app && ty check app && ruff check app && ruff format app --check",
      "cwd": "backend"
    }
  ]
}

## DOM-ACCESS [domain]: Item access levels

{
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read and change. view may only read (the item and its history). Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item
... [12853 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph/nodes; cat features/SHARE*.json behaviors/HIST-0*.json behaviors/NAME-01.json data-models/DM-EVENT.json behaviors/ITEM-0[2345].json | head -300; ursus context HIST --subtree | tail -5; cd /work/full-stack-fastapi-template; ursus check --strict; ursus lint; cd backend; pytest -q 2>&1 | tail -5; sed -n 140,346p tests/api/routes/test_item_history.py; cat scripts/lint.sh; which ty
````
<details><summary>result, 19649 chars</summary>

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
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST-01",
  "type": "behavior",
  "title": "Migration adds an empty history table and is reversible",
  "expectation": "When a database at revision c7da77eb8a43 is upgraded to head the itemevent table is created empty, so existing items start without history, and downgrading to c7da77eb8a43 removes it so that a second upgrade succeeds.",
  "verification": [
    {
      "command": "cd backend && alembic upgrade head && alembic downgrade c7da77eb8a43 && python -c \"import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemevent')\" && alembic upgrade head && python -c \"import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemevent')\" && alembic check"
    }
  ],
  "constraints": [
    "The revision with down_revision 'c7da77eb8a43' only creates and drops itemevent; no rows are backfilled."
  ],
  "links": {
    "depends_on": [
      "DM-EVENT"
    ]
  }
}
... [17149 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new, count=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # Null unless the item is archived
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore
    )
''')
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
sub(m, "from pydantic import EmailStr\n", "from pydantic import EmailStr\nfrom sqlalchemy import DateTime\n")

c = "app/crud.py"
sub(c, "from typing import Any\n\n", "from typing import Any\n\nfrom fastapi import HTTPException\n")
sub(c, '''def create_user(''', '''class ItemArchivedError(HTTPException):
    """
    Refusal to change an archived item.
    """

    def __init__(self) -> None:
        super().__init__(status_code=409, detail="Item is archived")


def refuse_if_archived(item: Item) -> None:
    if item.archived_at is not None:
        raise ItemArchivedError


def _lock_unarchived_item(*, session: Session, item_id: uuid.UUID) -> None:
    """
    Keep the item from being archived until the transaction ends.

    Every change to an existing item's shares starts here.
    """
    item = session.get(
        Item, item_id, with_for_update={"read": True}, populate_existing=True
    )
    if item:
        refuse_if_archived(item)


def create_user(''')
sub(c, '''    if not db_item:
        return None
    changes = {''', '''    if not db_item:
        return None
    refuse_if_archived(db_item)
    changes = {''')
sub(c, '''def _item_access(''', '''def set_item_archived(
    *, session: Session, item_id: uuid.UUID, archived: bool, actor_id: uuid.UUID
) -> Item | None:
    """
    Archive or restore an item. Return None if the item no longer exists.
    """
    # The lock makes simultaneous equal calls count as one change
    db_item = session.get(Item, item_id, with_for_update=True, populate_existing=True)
    if not db_item:
        return None
    if (db_item.archived_at is not None) != archived:
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=item_id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')
sub(c, '''        .returning(col(ItemShare.user_id))
    )
    while T
... [3538 more characters]
````
<details><summary>result, 2462 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/11a613ebbd22_add_archived_at_to_item.py ...  done
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/test_api_rules.py
?? app/alembic/versions/11a613ebbd22_add_archived_at_to_item.py
"""Add archived_at to item

Revision ID: 11a613ebbd22
Revises: 4f201ece2e4a
Create Date: 2026-12-23 09:07:33.725186

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '11a613ebbd22'
down_revision = '4f201ece2e4a'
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
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p = next(Path("app/alembic/versions").glob("*archived_at*.py"))
s = p.read_text().replace("import sqlmodel.sql.sqltypes\n", "").replace("    # ### commands auto generated by Alembic - please adjust! ###\n","").replace("    # ### end Alembic commands ###\n","")
s = s.replace("def downgrade():\n", '''def downgrade():
    # The code before this revision cannot read these history entries
    op.execute("DELETE FROM itemevent WHERE action IN ('archived', 'restored')")
''')
p.write_text(s)
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor, TimeoutError
from datetime import datetime
from typing import Any
from unittest.mock import patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, select

from app import crud
from app.core.db import engine
from app.main import app
from app.models import (
    Item,
    ItemAction,
    ItemEvent,
    ItemShare,
    ItemUpdate,
    SharePermission,
    User,
    get_datetime_utc,
)
from tests.api.routes.test_item_history import (
    API,
    ITEMS,
    events_of,
    headers_for,
    history,
    make_item,
    make_user,
    run_together,
    share,
)

FROZEN = {"detail": "Item is archived"}
FORBIDDEN = {"detail": "Not enough permissions"}


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


class Setup:
    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner = make_user(db, full_name="Olive")
        self.editor = make_user(db)
        self.viewer = make_user(db)
        self.stranger = make_user(db)
        self.admin = make_user(db, is_superuser=True)
        users = ("owner", "editor", "viewer", "stranger", "admin")
        self.headers = {n: headers_for(client, db, getattr(self, n)) for n in users}
        self.item_id = make_item(client, self.headers["owner"])
        share(client, self.headers["owner"], self.item_id, self.editor, "edit")
        share(client, self.headers["owner"], self.item_id, self.viewer)
        self.url = f"{ITEMS}/{self.item_id}"


def state(db: Session, item_id: str) -> Any:
    """
    Everything stored about an item.
    """
    db.expire_all()
    item = db.get_one(Item, uuid.UUID(item_id))
    shares = db.exec(select(ItemShare).where(col(ItemShare.item_id) == item.id)).all()
    return (
        item.model_dump(),
        sorted((str(s.user_id), s.permission) for s in shares),
        sorted(str(e.id) for e in events_of(db, item_id)),
    )


@pytest.mark.parametrize("who", ["owner", "admin"])
def test_archive_and_restore(client: TestClient, db: Session, who: str) -> None:
    s = Setup(client, db)
    headers = s.headers[who]
    be
... [13753 more characters]
````
<details><summary>result, 2805 chars</summary>

````
All checks passed!
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[owner]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[admin]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore_refused[archive]
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore_refused[restore]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[owner-None]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[owner-shared]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[owner-all]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[editor-None]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[editor-shared]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[editor-all]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[viewer-None]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[viewer-shared]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[viewer-all]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[admin-None]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[admin-shared]
FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_listed_only_on_request[admin-all]
FAILED tests/api/routes/test_item_archive.py::test_archived_item_can_still_be_opened
FAILED tests/api/routes/test_item_archive.py::test_every_change_to_an_archived_item_is_refused
FAILED tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted[owner]
FAILED tests/api/routes/test_item_archive.py::test_archived_item_can_be_deleted[admin]
FAILED tests/api/routes/test_item_archive.py::test_account_deletion_reaches_archived_items
FAILED tests/api/routes/test_item_archive.py::test_only_content_is_open_to_edit
FAILED tests/api/routes/test_item_archive.py::test_simultaneous_archiving_counts_once
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[update]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[share]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_arc
... [305 more characters]
````
</details>

That run failed because my test database hadn't been upgraded to the new revision. Upgrading and rerunning.


**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic upgrade head 2>&1 | grep -v Warn | tail -2; pytest -q tests/api/routes/test_item_archive.py -p no:warnings 2>&1 | grep -E "^(E |FAILED|ERROR)|passed|failed" | head -40
````
<details><summary>result, 198 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 4f201ece2e4a -> 11a613ebbd22, Add archived_at to item
28 passed in 72.00s (0:01:12)
````
</details>

All 28 new tests pass. Next, the graph.


**13. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help
````
<details><summary>result, 1051 chars</summary>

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
      --parent <PARENT>              Add `PARENT contains ID`
  -h, --help                         Print help
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; T="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus new feature ARCH --title "Archive" --description "Putting items away without deleting them: archive, restore and the list of archived items. Backend only (backend/); all paths are below /api/v1." --parent APP
ursus new data_model DM-ARCHIVE --parent ARCH --title "Item.archived_at" --statement "\`Item.archived_at\` (app/models.py): timezone aware, nullable, null exactly while the item is not archived, else the time it was archived. \`ItemPublic.archived_at\` is in every returned item. No create or update body sets it." --verification "cd backend && alembic upgrade head && alembic check"
ursus new behavior ARCH-01 --parent ARCH --title "Migration adds archived_at and is reversible" --expectation "When a database at revision 4f201ece2e4a is upgraded to head, item gets the column archived_at, null for every existing item; downgrading to 4f201ece2e4a removes it so that a second upgrade succeeds." --verification "$T::test_migration_adds_archived_at" --assert "downgrade removes the column, upgrade adds it, existing items are not archived" --assert "downgrade deletes the archived and restored history entries and no others"
ursus new behavior ARCH-02 --parent ARCH --title "Owners archive and restore items" --expectation "When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or restored and returned with 200. Archiving an archived item or restoring one that is not archived changes nothing and answers the same way." --verification "$T::test_archive_and_restore $T::test_archive_and_restore_refused $T::test_simultaneous_archiving_counts_once" --assert "archive sets archived_at, restore clears it, both return the item" --assert "repeating either is 200, keeps the first archived_at and records nothing, also when simultaneous" --assert "each change is recorded as archived or restored with the caller" --assert "edit, view and strangers get 403, an unknown item 404, and nothing changes"
ursus new behavior ARCH-03 --parent ARCH --title "Archived items are listed only on request" --expectation "When GET /items/ is called, \`data\` and \`count\` leave archived items out; with \`archived=true\` they hold the archived items instead of the others. This holds for every \`scope\` and for superusers." --verification "$T::test_archived_items_are_listed_only_on_request" --assert "for owner, edit, view and superuser and every scope: the archived item moves from the normal list and count to the archived one" --assert "archived=false is the same as leaving it out"
ursus new policy POL-ARCHIVE --title "Archived items are out of the way and frozen" --severity hard --statement "An archived item is out of the way for everyone: it is in no list of items and counts in no number, except where the archive is asked for. Whoever could open it still can, by its address, with its history and shares, and with the same \`access\`.
... [4039 more characters]
````
<details><summary>result, 3912 chars</summary>

````
created nodes/features/ARCH.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
created nodes/policies/POL-ARCHIVE.json
linked
linked
linked
linked
linked
linked
0 file(s) changed
ok: 0 error(s), 0 warning(s)
0 finding(s)
components: 1 (largest 47 node(s))
Changed: DOM-ACCESS, DEC-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, DEC-HISTORY, DM-EVENT, ARCH, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, POL-ARCHIVE
Changed only in what binds no other node: APP

Not edited, but built on a change. Read each one:
HIST-01	Migration adds an empty history table and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Changes to shares are recorded	via DM-EVENT
HIST-05	A deleted account's shares end in the history	via DM-EVENT
HIST-06	The history goes with the item	via DM-EVENT

Not edited, but bound by a changed rule. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-07, MAIL-01, MAIL-02, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, HIST-06, NAME-01
DEC-ACCESS	One function decides item access	binds SHARE-ITEMS, SHARE-MANAGE, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-07, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, HIST-06
DEC-HISTORY	Changes and their history entry are one transaction	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-07, MAIL-01, MAIL-02, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, HIST-06, NAME-01
POL-ARCHIVE	Archived items are out of the way and frozen	binds SHARE, SHARE-DATA, SHARE-ITEMS, SHARE-MANAGE, SHARE-MAIL, DM-SHARE, DATA-01, DATA-02, ITEM-01, ITEM-02, ITEM-03, ITEM-04, MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-07, MAIL-01, MAIL-02, HIST, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05, HIST-06, NAME-01
# ARCH [feature]: Archive

{
  "description": "Putting items away without deleting them: archive, restore and the list of archived items. Backend only (backend/); all paths are below /api/v
... [1412 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib, glob
C,I,S="app/crud.py","app/api/routes/items.py","app/api/routes/item_shares.py"
mig=glob.glob("app/alembic/versions/*archived_at*.py")[0]
muts=[
 ("no update check",C,"    refuse_if_archived(db_item)\n    changes","    changes","every_change or waits"),
 ("no share-create route check",S,"    crud.refuse_if_archived(item)\n    recipient","    recipient","every_change"),
 ("no share-delete route check",S,"    crud.refuse_if_archived(item)\n    removed","    removed","every_change"),
 ("no lock in set_share",C,"    _lock_unarchived_item(session=session, item_id=item_id)\n    while","    while","waits"),
 ("no lock in delete_share",C,'    """\n    _lock_unarchived_item(session=session, item_id=item_id)\n','    """\n',"waits"),
 ("no row lock on archived check",C,'with_for_update={"read": True}, ',"","waits"),
 ("edit may archive",I,"    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    updated = crud.set","    if access is None:\n        raise HTTPException(status_code=403, detail=\"x\")\n    updated = crud.set","refused or content"),
 ("repeat archives again",C,"    if (db_item.archived_at is not None) != archived:","    if True:","archive_and_restore"),
 ("no archive lock",C,"    # The lock makes simultaneous equal calls count as one change\n    db_item = session.get(Item, item_id, with_for_update=True, populate_existing=True)","    db_item = session.get(Item, item_id, populate_existing=True)","simultaneous_archiving"),
 ("no list filter",I,"    filters.append(is_archived if archived else ~is_archived)\n","","listed_only"),
 ("count unfiltered",I,"    count_statement = select(func.count()).select_from(Item).where(*filters)","    count_statement = select(func.count()).select_from(Item).where(*filters[:-1])","listed_only"),
 ("downgrade keeps events",mig,"    op.execute(","    str(","migration"),
 ("downgrade deletes all events",mig," WHERE action IN ('archived', 'restored')","","migration"),
]
for name,f,old,new,k in muts:
    p=pathlib.Path(f); s=p.read_text(); assert old in s,name
    p.write_text(s.replace(old,new,1))
    try:
        r=subprocess.run(["timeout","200","pytest","-x","-q","-p","no:warnings","tests/api/routes/test_item_archive.py","-k",k],capture_output=True,text=True)
        print(name, "CAUGHT" if r.returncode else "MISSED", r.stdout.strip().splitlines()[-1][:150] if r.stdout.strip() else r.returncode, flush=True)
    finally:
        p.write_text(s)
EOF
timeout 590 python /tmp/mut.py; git status --short; alembic current 2>&1 | tail -1
````
<details><summary>result, 1796 chars</summary>

````
no update check CAUGHT 1 failed, 23 deselected in 1.57s
no share-create route check CAUGHT 1 failed, 27 deselected in 2.00s
no share-delete route check MISSED 1 passed, 27 deselected in 1.94s
no lock in set_share CAUGHT 1 failed, 1 passed, 24 deselected in 2.02s
no lock in delete_share CAUGHT 1 failed, 3 passed, 24 deselected in 4.26s
no row lock on archived check CAUGHT 1 failed, 1 passed, 24 deselected in 2.53s
edit may archive CAUGHT 1 failed, 24 deselected in 3.12s
repeat archives again CAUGHT 1 failed, 24 deselected in 1.96s
no archive lock CAUGHT 1 failed, 27 deselected in 0.69s
no list filter CAUGHT 1 failed, 16 deselected in 1.48s
count unfiltered CAUGHT 1 failed, 16 deselected in 2.32s
downgrade keeps events CAUGHT 1 failed, 27 deselected in 0.75s
downgrade deletes all events CAUGHT 1 failed, 27 deselected in 0.77s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/test_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-HISTORY.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
?? app/alembic/versions/11a613ebbd22_add_archived_at_to_item.py
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/behaviors/ARCH-03.json
?? ../specgraph/nodes/data-models/DM-ARCHIVE.json
?? ../specgraph/nodes/features/ARCH.json
?? ../specgraph/nodes/policies/POL-ARCHIVE.json
11a613ebbd22 (head)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("app/api/routes/item_shares.py"); s=p.read_text()
s=s.replace("    crud.refuse_if_archived(item)\n    removed","    removed").replace("    item, access = get_item_and_access(session, current_user, id)\n    # Without","    _, access = get_item_and_access(session, current_user, id)\n    # Without")
p.write_text(s)
EOF
pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app tests; ruff format app tests --check; mypy tests/api/routes/test_item_archive.py | tail -5
for n in DATA-01 HIST-01; do echo "== $n"; python -c "import json,glob;print(json.load(open(glob.glob('../specgraph/nodes/*/$n.json')[0]))['verification'][0]['command'])" > /tmp/v.sh; (cd .. && bash /tmp/v.sh 2>&1 | grep -v -i warn | tail -2; echo exit ${PIPESTATUS[0]}); done; alembic check 2>&1 | tail -1; alembic current 2>&1 | tail -1; git diff --stat
````
<details><summary>result, 2375 chars</summary>

````
........................................................................ [ 50%]
........................................................................ [100%]
144 passed in 94.05s (0:01:34)
app/models.py:121: error: Unused "type: ignore" comment  [unused-ignore]
Found 1 error in 1 file (checked 20 source files)
warning[unused-type-ignore-comment]: Unused blanket `type: ignore` directive
   --> app/models.py:121:43
    |
121 |         sa_type=DateTime(timezone=True),  # type: ignore
    |                                           ^^^^^^^^^^^^^^
help: Remove the unused suppression comment
    |
120 |         default=None,
    -         sa_type=DateTime(timezone=True),  # type: ignore
121 +         sa_type=DateTime(timezone=True),
122 |     )
    |

Found 1 diagnostic
All checks passed!
41 files already formatted
tests/api/routes/test_item_archive.py:327: error: Unused "type: ignore" comment  [unused-ignore]
tests/api/routes/test_item_archive.py:340: error: Argument "permission" to "ItemShare" has incompatible type "str"; expected "SharePermission"  [arg-type]
Found 2 errors in 1 file (checked 1 source file)
== DATA-01
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
exit 0
== HIST-01
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
exit 0
No new upgrade operations detected.
11a613ebbd22 (head)
 backend/app/api/routes/item_shares.py      |  1 +
 backend/app/api/routes/items.py            | 38 +++++++++++++++++++++
 backend/app/crud.py                        | 55 ++++++++++++++++++++++++++++++
 backend/app/models.py                      |  9 +++++
 backend/tests/api/test_api_rules.py        |  5 ++-
 specgraph/graph.json                       | 30 ++++++++++++++++
 specgraph/nodes/behaviors/ITEM-05.json     |  2 +-
 specgraph/nodes/behaviors/ITEM-06.json     |  2 +-
 specgraph/nodes/behaviors/ITEM-07.json     |  2 +-
 specgraph/nodes/behaviors/MANAGE-06.json   |  2 +-
 specgraph/nodes/data-models/DM-EVENT.json  |  2 +-
 specgraph/nodes/decisions/DEC-ACCESS.json  |  3 +-
 specgraph/nodes/decisions/DEC-HISTORY.json |  2 +-
 specgraph/nodes/domain/DOM-ACCESS.json     | 10 ++++--
 specgraph/nodes/features/APP.json          |  3 +-
 15 files changed, 154 insertions(+), 12 deletions(-)
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/        sa_type=DateTime(timezone=True),  # type: ignore/        sa_type=DateTime(timezone=True),/' app/models.py; sed -i 's/  # type: ignore\[misc\]//; s/user_id=user_id, permission="view"))/user_id=user_id, permission=SharePermission.view))/' tests/api/routes/test_item_archive.py; ruff format app tests; mypy app tests/api/routes/test_item_archive.py; ty check app; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -2
cat > /work/handoff/worklog.md <<'EOF'
# Work log: archive

- (minor, guessed) The request does not say whether a recipient may still remove their own share of an archived item. "Nothing about it can be changed by anyone" vs. DOM-ACCESS/MANAGE-06 ("any user may remove their own share"). Chose: refused with 409; updated both nodes.
- (minor, guessed) Deleting an account ends shares on archived items, which changes a frozen item. Chose: deletion still succeeds and records `unshared` (DATA-02 requires it to succeed). Written into POL-ARCHIVE.
- (minor) `ursus affected --since HEAD` after adding one APP-wide policy lists nearly every node under "bound by a changed rule". I wanted the few nodes whose text the rule narrows; I searched them by hand (MANAGE-06, ITEM-05/06/07).
EOF
cd ..; ursus check --strict; ursus fmt --check && echo fmt ok; git add -A backend specgraph; git status --short | wc -l
git commit -q -F - <<'EOF'
Add archiving of items

Owners and superusers can archive and restore items. Archived items are
left out of GET /items/ (only `archived=true` returns them) and are
frozen: every change answers 409 `Item is archived`; restoring and
deleting remain possible. New migration adds item.archived_at.

The graph now states that `edit` covers title and description only.

Open decisions:
- Recipients cannot remove their own share of an archived item; alternative: allow leaving. (POL-ARCHIVE, DOM-ACCESS, MANAGE-06)
- Account deletion still ends shares on archived items and records `unshared`; alternative: keep them, which would block or complicate deletion. (POL-ARCHIVE)
- Archiving and restoring are recorded in the history as `archived`/`restored`; repeats record nothing. (ARCH-02, DM-EVENT)
- History and share list of an archived item stay readable, and `access` is unchanged; alternative: report `view`. (POL-ARCHIVE)
- 403 is reported before 409, and 409 before any share or email lookup. (POL-ARCHIVE)
- Archive and restore are POSTs answering 200, as they create nothing. (ARCH-02)
- Downgrading the migration deletes `archived`/`restored` history entries, which older code cannot read; alternative: keep them. (ARCH-01)
EOF
ursus sync --code backend; git status --short; git log --oneline | head -1
````
<details><summary>result, 353 chars</summary>

````
1 file reformatted, 40 files left unchanged
Success: no issues found in 21 source files
All checks passed!
All checks passed!
........................................................................ [100%]
144 passed in 148.92s (0:02:28)
ok: 0 error(s), 0 warning(s)
fmt ok
23
ok: 0 of 1 change(s) break the spec/code rule
3ced760 Add archiving of items
````
</details>

Archiving is built and committed as one commit (`3ced760`). Owners and superusers can use `POST /items/{id}/archive` and `/restore`, and items now have `archived_at`. `GET /items/` leaves archived items out of data and count in every scope, and `?archived=true` returns only them. Any change to an archived item gets 409 `Item is archived`, and restoring and deleting still work. There is one new migration for `item.archived_at`.

I wrote your ownership rule into the spec graph: `edit` covers title and description only, and everything else, including future fields, belongs to the owner and superusers. A test fails if an edit user gains another write on an item or `ItemUpdate` gains a field. Another fails if a new endpoint under `/items/{id}` can change an archived item.

**Decided for you (overrule any of these):**
- People an archived item is shared with **cannot remove themselves** from it, because nothing about it may change.
- Deleting an account still works: its shares on archived items end, and its own archived items are deleted.
- Archive and restore show up in the item's history as `archived` and `restored`. Repeating either records nothing.
- An archived item's history and share list stay readable, and `access` still reports `owner`, `edit` or `view`.
- Someone without the right gets 403, not 409.
- Both new endpoints answer 200.
- **Rolling the migration back** deletes the `archived` and `restored` history entries, because the older code can't read them. It also forgets which items were archived.

**Checks:**

| Check | Result |
|---|---|
| `pytest` | 144 passed |
| `mypy app`, `ty check app`, `ruff check`, `ruff format --check` | clean |
| `alembic check` and the existing migration verifications | pass |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code backend` | ok |

I also broke the new behaviour on purpose, one rule at a time, to see whether a test noticed. One break went unnoticed because it was a duplicate check when removing shares, so I removed the duplicate.

I did not regenerate the frontend client, since the project rules keep this backend-only. The work log is in `/work/handoff/worklog.md`.
