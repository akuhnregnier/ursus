# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head; git status; ls -a . specgraph backend .claude/skills /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 899 chars</summary>

````
Exit code 1
6c35f48 Add item history and stop showing other people's email addresses
24a5362 Initial commit
On branch main
nothing to commit, working tree clean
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
````
</details>

**2. Skill** 
````
{
 "skill": "ursus-implement"
}
````
<details><summary>result, 32 chars</summary>

````
Launching skill: ursus-implement
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 15011 chars</summary>

````
# Nodes

PRODUCT [feature]: The product
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Items that exist already start with an empty history
  NAMES [feature]: How people are shown to each other
    NAMES-01 [behavior]: User responses hide other people's addresses
    NAMES-02 [behavior]: Password mail and its preview use the name
  SHARE [feature]: Share items with other users
    SHARE-DATA [feature]: Share storage
      DATA-01 [behavior]: Migration adds the share table and is reversible
      DATA-02 [behavior]: Shares disappear with the item or either account
      DM-SHARE [data_model]: ItemShare table
    SHARE-ITEMS [feature]: Item endpoints for shared users
      ITEM-01 [behavior]: Shared users can read the item
      ITEM-02 [behavior]: Edit permission allows changing the item
      ITEM-03 [behavior]: Shared users cannot delete the item
      ITEM-04 [behavior]: Every returned item says what the caller may do
      ITEM-05 [behavior]: Listing without scope is unchanged
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [behavior]: Owner shares an item by email
      MANAGE-02 [behavior]: Sharing again changes the permission
      MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused
      MANAGE-04 [behavior]: List an item's shares
      MANAGE-05 [behavior]: Owner ends a share
      MANAGE-06 [behavior]: Recipients can remove themselves
      MANAGE-07 [behavior]: Others cannot manage shares

# Rules that bind them

## POL-HISTORY [policy, hard]: An item's history is complete

Whatever people do to an item, or to who can reach it, is recorded in that item's history, no matter who does it (superusers included) and through which route or helper, including ways added later. It is written in the same database transaction as the change, naming the person who did it. Saving or sharing without changing anything records nothing.
- The actions today: created, changed, shared, permission_changed, unshared. A new way of acting on an item or its access adds its entry, with a new action if none
... [12511 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context PRODUCT HIST-01 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 DM-EVENT
````
<details><summary>result, 15272 chars</summary>

````
# PRODUCT [feature]: The product

The application's API and mails, backend/ side. All paths are below /api/v1.

Rules: the shared ones
Contains: HISTORY, NAMES, SHARE

# HIST-01 [behavior]: Read an item's history

When anyone who can open an item (owner, edit, view or superuser) calls GET /items/{id}/history, they get {data, count} with entries {action, by, at}, newest first, paged by skip and limit.
- by is the person's name (POL-NAMES), at the time of the event, count all entries of the item regardless of skip and limit.
- Decision: skip default 0, limit default 100, both at least 0; limit above 100 is 422. Errors: unknown item 404, no access 403.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Implements: DOM-ACCESS
Depends on: DM-EVENT

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superus
... [12772 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py; ls app/api/routes app/alembic/versions tests tests/*/ tests/api/routes; grep -rn "Item\b\|item" app --include=*.py -il
````
<details><summary>result, 26974 chars</summary>

````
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
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


def display_name(user: User | None) -> str:
    """
    What other people see instead of an email address.

    None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.rsplit("@", 1)[0]


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only set on the caller's own account
    email: EmailStr | None = None
    name: str
    full_name: str | None = None
    is_active: bool
    is_superuser: bool
    created_at: datetime | None = None


class UsersPublic(SQLModel):
    data: list[UserPublic]
  
... [24474 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat tests/api/test_api_rules.py backend/tests/api/test_api_rules.py 2>/dev/null; cd backend; cat tests/api/routes/test_item_history.py tests/conftest.py tests/utils/item.py tests/utils/user.py; cat app/alembic/versions/d2a23ac48503_add_itemevent_table.py; grep -n "def test_" tests/api/routes/test_items_sharing.py | head -30
````
<details><summary>result, 17356 chars</summary>

````
"""
Rules for every part of the API added after item history (POL-NEW-API).

A new operation is checked without being listed here.
"""

from collections.abc import Iterator
from typing import Any

from app.core.config import settings
from app.main import app

API = settings.API_V1_STR

# Existed before the rules; do not add to these
OLD_LISTS = {f"{API}/items/", f"{API}/users/", f"{API}/items/{{id}}/shares"}
OLD_CREATING = {
    f"{API}/items/",
    f"{API}/users/",
    f"{API}/users/signup",
    f"{API}/items/{{id}}/shares",
    f"{API}/private/users/",
}
# POSTs that create nothing
NOT_CREATING = {
    f"{API}/login/access-token",
    f"{API}/login/test-token",
    f"{API}/password-recovery/{{email}}",
    f"{API}/password-recovery-html-content/{{email}}",
    f"{API}/reset-password/",
}


def operations() -> Iterator[tuple[str, str, dict[str, Any]]]:
    for path, methods in app.openapi()["paths"].items():
        for method, operation in methods.items():
            yield path, method, operation


def test_new_lists_give_at_most_100() -> None:
    checked = []
    for path, method, operation in operations():
        for parameter in operation.get("parameters", []):
            old = method == "get" and path in OLD_LISTS
            if parameter["name"] != "limit" or old:
                continue
            assert parameter["schema"].get("maximum", 101) <= 100, path
            checked.append(path)
    assert f"{API}/items/{{id}}/history" in checked


def test_new_creating_operations_answer_201() -> None:
    for path, method, operation in operations():
        if method == "post" and path not in OLD_CREATING | NOT_CREATING:
            assert "201" in operation["responses"], path
import uuid
from collections.abc import Generator
from datetime import datetime
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.core.config import settings
from app.models import Item, ItemEvent, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    """No test may reach SMTP."""
    with patch("app.api.routes.item_shares.send_email"):
        yield


def person(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user = create_random_user(db)
    user.full_name = full_name or
... [14856 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context POL-HISTORY HIST-01 --checks; cat specgraph/graph.json | head -80; ls specgraph/nodes; cat specgraph/nodes/{POL-HISTORY,DOM-ACCESS,HIST-01,ITEM-02,SHARE,HISTORY,PRODUCT,DEC-ACCESS}*.json; cat /opt/ursus/docs/node-types.md
````
<details><summary>result, 10257 chars</summary>

````
cd backend && pytest tests/api/routes/test_item_history.py
  for POL-HISTORY, HIST-01
  - create, change, share, permission change and removal of a share each record one entry
  - account deletion records unshared on every item the account had a share on
  - saving or sharing without a change records nothing
  - owner, editor, viewer and superuser can read; others get 403, unknown item 404
  - newest first, only this item's entries, count is the total while skip/limit page
  - limit 101 is 422, limit 100 is accepted
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
  for DEC-ACCESS
cd backend && pytest tests/api/routes/test_names.py
  for POL-NAMES
cd backend && pytest tests/api/test_api_rules.py
  for POL-NEW-API
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
{
  "specgraphVersion": "1.0.0",
  "root": "PRODUCT",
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
      "i
... [7757 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -30; cd specgraph/nodes; cat policies/POL-HISTORY.json domain/DOM-ACCESS.json behaviors/ITEM-05.json behaviors/ITEM-02.json behaviors/MANAGE-06.json data-models/DM-EVENT.json features/*HIST*; cd ../../backend; cat app/api/deps.py app/api/routes/users.py | grep -n -i -B2 -A2 item; sed -n 270,420p tests/api/routes/test_items_sharing.py; grep -rn "alembic\|downgrade" tests | head
````
<details><summary>result, 13208 chars</summary>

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
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-HISTORY",
  "type": "policy",
  "title": "An item's history is complete",
  "statement": "Whatever people do to an item, or to who can reach it, is recorded in that item's history, no matter who does it (superusers included) and through which route or helper, including ways added later. It is written in the same database transaction as the change, naming the person who did it. Saving or sharing without changing anything records nothing.",
  "severity": "hard",
  "constraints": [
    "The actions today: created, changed, shared, permission_changed, unshared. A new way of acting on an item or its access adds its entry, with a new action if none of these says what happened.",
    "A share that disappears because an account is d
... [10708 more characters]
````
</details>

I've read the graph and the code. Next I'm writing the archive rules into the spec graph, then implementing them with tests.


**9. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /tmp/g.sh <<'EOF'
set -e
T=tests/api/routes/test_item_archive.py
C="cd backend && pytest $T"
ursus new feature ARCHIVE --title "Put items away" --description "Items can be archived instead of deleted, and restored later." --parent PRODUCT

ursus new policy POL-OWNER --title "Editors work on content, everything else is the owner's" --severity hard \
 --statement "People with edit work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers. This stays so whatever is added to items: a new field or operation is the owner's and superusers', not an editor's." \
 --constraint "The one exception is that any user may remove their own share (never on an archived item, POL-ARCHIVE)." \
 --verification "$C -k 'owner_only or editor'" \
 --assert "every operation on one item that changes something, except PUT and removing one's own share, refuses an edit user with 403, operations added later included" \
 --assert "the fields a PUT can set are exactly title and description" \
 --link constrains:PRODUCT

ursus new policy POL-ARCHIVE --title "Archived items are out of the way and frozen" --severity hard \
 --statement "What is archived is out of the way, for everyone: it is in no list of items and counts in no number; only those who ask for the archive get it. An archived item is frozen: whoever could open it still can, by its address, but nothing about it can be changed any more, by anyone, superusers included, through any route, including ways added later. Such a request gets 409 \`Item is archived\`. Only restoring and deleting it are possible." \
 --constraint "The 409 comes after 404 and 403 (DOM-ACCESS) and before anything else, and is given also when the request would change nothing. Archiving and restoring are the exception: repeating them is no error." \
 --constraint "The check holds under concurrency: every route that changes an item or its access reads the item with its row lock before looking at archived_at, so it cannot slip past an archiving in progress." \
 --constraint "Deleting an account is not a change to an item: it stays possible and also ends the account's shares on archived items, recorded as POL-HISTORY says." \
 --verification "$C" \
 --assert "every operation on one item that changes something, except restore, archive and deleting the item, answers 409 on an archived item, operations added later included" \
 --assert "owner, superuser, editor and viewer can still open the item, its history and (owner, superuser) its shares" \
 --assert "a change waiting for an archiving in progress is refused" \
 --assert "deleting an account ends its shares on archived items and records unshared" \
 --link constrains:PRODUCT

ursus new data_model DM-ARCHIVE --title "Item.archived_at" --parent ARCHIVE \
 --statement "Item has archived_at: nullable, timezone aware, null as lon
... [4939 more characters]
````
<details><summary>result, 1466 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-OWNER.json
created nodes/policies/POL-ARCHIVE.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
formatted nodes/domain/DOM-ACCESS.json
formatted nodes/behaviors/ITEM-05.json
formatted nodes/behaviors/ITEM-06.json
formatted nodes/behaviors/ITEM-07.json
formatted nodes/behaviors/MANAGE-06.json
formatted nodes/policies/POL-HISTORY.json
formatted nodes/data-models/DM-EVENT.json
7 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, POL-HISTORY, DM-EVENT, ARCHIVE, POL-OWNER, POL-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: PRODUCT

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-02	Items that exist already start with an empty history	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 20 nodes
POL-HISTORY	An item's history is complete	binds 26 nodes
POL-OWNER	Editors work on content, everything else is the owner's	binds 26 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 26 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Now the code.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/c.py <<'P'
def sub(path, a, b, count=1):
    s=open(path).read()
    assert s.count(a)==count,(path,a,s.count(a))
    open(path,'w').write(s.replace(a,b))
m='app/models.py'
sub(m,'''# Properties to receive on item update
class''','''# Properties to receive on item update. Editors may send these, so only content
# belongs here: title and description. Anything else about an item is the owner's.
class''')
sub(m,'''    )
    owner: User | None = Relationship(back_populates="items")
''','''    )
    # Null as long as the item is not archived
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore
    )
    owner: User | None = Relationship(back_populates="items")
''')
sub(m,'from sqlmodel import Field, Relationship, SQLModel, String','from sqlmodel import DateTime, Field, Relationship, SQLModel, String')
sub(m,'''    unshared = "unshared"
''','''    unshared = "unshared"
    archived = "archived"
    restored = "restored"
''')
sub(m,'''    created_at: datetime | None = None
    access: ItemAccess
''','''    created_at: datetime | None = None
    archived_at: datetime | None
    access: ItemAccess
''')

sub('app/crud.py','''def _item_access(''','''def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore. The caller holds the item's row lock.
    """
    if archived != (db_item.archived_at is not None):
        db_item.archived_at = get_datetime_utc() if archived else None
        session.add(db_item)
        record_item_event(
            session=session,
            item_id=db_item.id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(db_item)
    return db_item


def _item_access(''')

sub('app/api/deps.py','from app.models import TokenPayload, User','from app.models import Item, TokenPayload, User')
open('app/api/deps.py','a').write('''

def check_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item.

    Every route that changes an item or its access calls this, after the
    permission check, on an item it read with its row lock. Restoring and
    deleting are the only exceptions.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
''')

i='app/api/routes/items.py'
sub(i,'from app.api.deps import CurrentUser, SessionDep','from app.api.deps import CurrentUser, SessionDep, check_not_archived')
sub(i,'''    scope: Literal["shared", "all"] | None = None,
) -> Any:''','''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(i,'''    with you. `all`: own items and items shared with you.
''','''    with you. `all`: own items and items shared with you.
    Archived items are left out; `archived=true` returns onl
... [4355 more characters]
````
<details><summary>result, 3059 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/570985b5f858_add_item_archived_at.py ...  done
 M app/api/deps.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_items_sharing.py
 M tests/api/test_api_rules.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/ITEM-06.json
 M ../specgraph/nodes/behaviors/ITEM-07.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../spe
... [559 more characters]
````
</details>

**11. Bash** 
````
sed -i 's/^from sqlmodel import Session, func, select$/from sqlmodel import Session, col, func, select/' tests/api/routes/test_items_sharing.py && ursus show DATA-01 HIST-02; grep -rln "alembic" tests; grep -n "alembic\|command\.\|def test" -A2 tests/api/routes/test_item_history.py tests/scripts/*.py | grep -i alembic; cat app/alembic/env.py; cat app/alembic/versions/570985*
````
<details><summary>result, 3132 chars</summary>

````
error: unexpected argument 'HIST-02' found

Usage: ursus show [OPTIONS] <ID>

For more information, try '--help'.
import os
from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
assert config.config_file_name is not None
fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
# target_metadata = None

from app.models import SQLModel  # noqa
from app.core.config import settings # noqa

target_metadata = SQLModel.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def get_url():
    return str(settings.DATABASE_URL)


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = get_url()
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True, compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    configuration = config.get_section(config.config_ini_section)
    assert configuration is not None
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata, compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
"""Add item archived_at

Revision ID: 570985b5f858
Revises: d2a23ac48503
Cr
... [632 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && for n in DATA-01 HIST-02; do ursus show $n; done
````
<details><summary>result, 979 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-DATA	Share storage
# HIST-02 [behavior]: Items that exist already start with an empty history

When the database is upgraded to head the itemevent table is created empty, and downgrading to c7da77eb8a43 removes it so that a second upgrade succeeds.
- The migration only creates and drops itemevent; existing rows are not altered and no history is backfilled.
--- links out:
depends_on	DM-EVENT	ItemEvent table
--- linked from:
contains	HISTORY	What happened to an item
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend && python - <<'P'
p='app/alembic/versions/570985b5f858_add_item_archived_at.py'
s=open(p).read()
s=s.replace("""    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column""","""    # The code before this revision cannot show these history entries
    op.execute("DELETE FROM itemevent WHERE action IN ('archived', 'restored')")
    op.drop_column""")
open(p,'w').write(s)
P
cat > tests/api/routes/test_item_archive.py <<'EOF'
import os
import subprocess
import sys
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from httpx import Response
from sqlalchemy import create_engine, make_url, text
from sqlmodel import Session, col, func, select

from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import Item, ItemEvent, ItemShare, ItemUpdate, User
from tests.utils.user import authentication_token_from_email, create_random_user

API = settings.API_V1_STR
ITEMS = f"{API}/items"
ONE_ITEM = f"{ITEMS}/{{id}}"
BACKEND = Path(__file__).parents[3]


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    """No test may reach SMTP."""
    with patch("app.api.routes.item_shares.send_email"):
        yield


class Person:
    def __init__(
        self, client: TestClient, db: Session, *, is_superuser: bool = False
    ) -> None:
        user = create_random_user(db)
        user.full_name = f"Person {uuid.uuid4()}"
        user.is_superuser = is_superuser
        db.add(user)
        db.commit()
        db.refresh(user)
        self.id = user.id
        self.email = user.email
        self.name = user.full_name
        self.headers = authentication_token_from_email(
            client=client, email=user.email, db=db
        )


class Scene:
    """An item with an editor and a viewer, plus a superuser and a stranger."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.client = client
        self.owner, self.editor, self.viewer, self.stranger = (
            Person(client, db) for _ in range(4)
        )
        self.admin = Person(client, db, is_superuser=True)
        self.item_id = new_item(client, self.owner)
        self.url = f"{ITEMS}/{self.item_id}"
        for person, permission in ((self.editor, "edit"), (self.viewer, "view")):
            response = self.share(self.owner, person, permission)
            assert response.status_code == 200

    def share(self, by: Person, with_: Person, permission: str) -> Response:
        return self.client.post(
            f"{self.url}/shares",
            headers=by.headers,
            json={"email": with_.email, "permission": permission},
        )

    def act(self
... [15792 more characters]
````
<details><summary>result, 3068 chars</summary>

````
1 file reformatted, 32 files left unchanged
All checks passed!
app/models.py:115: error: Unused "type: ignore" comment  [unused-ignore]
Found 1 error in 1 file (checked 20 source files)
warning[unused-type-ignore-comment]: Unused blanket `type: ignore` directive
   --> app/models.py:115:43
    |
115 |         sa_type=DateTime(timezone=True),  # type: ignore
    |                                           ^^^^^^^^^^^^^^
help: Remove the unused suppression comment
    |
114 |         default=None,
    -         sa_type=DateTime(timezone=True),  # type: ignore
115 +         sa_type=DateTime(timezone=True),
116 |     )
    |

Found 1 diagnostic
20 files already formatted
FAILED tests/api/routes/test_users.py::test_register_user - sqlalchemy.exc.Pe...
FAILED tests/api/routes/test_users.py::test_update_user - sqlalchemy.exc.Pend...
FAILED tests/api/routes/test_users.py::test_update_user_email_exists - sqlalc...
FAILED tests/api/routes/test_users.py::test_delete_user_me - sqlalchemy.exc.P...
FAILED tests/api/routes/test_users.py::test_delete_user_super_user - sqlalche...
FAILED tests/api/routes/test_users.py::test_delete_user_current_super_user_error
FAILED tests/crud/test_user.py::test_create_user - sqlalchemy.exc.PendingRoll...
FAILED tests/crud/test_user.py::test_authenticate_user - sqlalchemy.exc.Pendi...
FAILED tests/crud/test_user.py::test_not_authenticate_user - sqlalchemy.exc.P...
FAILED tests/crud/test_user.py::test_check_if_user_is_active - sqlalchemy.exc...
FAILED tests/crud/test_user.py::test_check_if_user_is_active_inactive - sqlal...
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser - sqlalchemy....
FAILED tests/crud/test_user.py::test_check_if_user_is_superuser_normal_user
FAILED tests/crud/test_user.py::test_get_user - sqlalchemy.exc.PendingRollbac...
FAILED tests/crud/test_user.py::test_update_user - sqlalchemy.exc.PendingRoll...
FAILED tests/crud/test_user.py::test_authenticate_user_with_bcrypt_upgrades_to_argon2
ERROR tests/api/routes/test_items.py::test_read_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_update_item_not_enough_permissions
ERROR tests/api/routes/test_items.py::test_delete_item_not_enough_permissions
ERROR tests/api/routes/test_login.py::test_recovery_password - sqlalchemy.exc...
ERROR tests/api/routes/test_login.py::test_recovery_password_user_not_exits
ERROR tests/api/routes/test_users.py::test_get_users_normal_user_me - sqlalch...
ERROR tests/api/routes/test_users.py::test_get_existing_us
... [568 more characters]
````
</details>

**14. Bash** 
````
sed -i 's/sa_type=DateTime(timezone=True),  # type: ignore/sa_type=DateTime(timezone=True),/' app/models.py; alembic current 2>&1 | tail -1; pytest -q -x 2>&1 | grep -v Warn | grep -E "Error|error|FAIL|passed" | head -30
````
<details><summary>result, 949 chars</summary>

````
d2a23ac48503
=================================== FAILURES ===================================
E           psycopg.errors.UndefinedColumn: column "archived_at" of relation "item" does not exist
../.venv/lib/python3.14/site-packages/starlette/middleware/errors.py:186: in __call__
../.venv/lib/python3.14/site-packages/starlette/middleware/errors.py:164: in __call__
E           sqlalchemy.exc.ProgrammingError: (psycopg.errors.UndefinedColumn) column "archived_at" of relation "item" does not exist
E           (Background on this error at: https://sqlalche.me/e/20/f405)
../.venv/lib/python3.14/site-packages/psycopg/cursor.py:117: ProgrammingError
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 500 Internal Server Error"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/ "HTTP/1.1 500 Internal Server Error"
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore - sqla...
````
</details>

**15. Bash** 
````
alembic upgrade head >/dev/null 2>&1; alembic current 2>&1 | tail -1; alembic check 2>&1 | tail -1; ruff check app tests; mypy app; ty check app; ruff format app tests --check; pytest -q 2>&1 | grep -E "^FAILED|^ERROR|passed|^E " | head -40
````
<details><summary>result, 199 chars</summary>

````
570985b5f858 (head)
No new upgrade operations detected.
All checks passed!
Success: no issues found in 20 source files
All checks passed!
41 files already formatted
143 passed, 202 warnings in 50.30s
````
</details>

All 143 tests pass and lint and types are clean. Next I'm breaking each rule in the source on purpose to confirm a test catches it.


**16. Bash** 
````
cat > /tmp/mut.py <<'P'
import subprocess
I='app/api/routes/items.py'; S='app/api/routes/item_shares.py'; C='app/crud.py'; D='app/api/deps.py'
M='app/alembic/versions/570985b5f858_add_item_archived_at.py'
muts=[
 ('PUT no freeze',I,'    check_not_archived(item)\n','',1),
 ('share no freeze',S,'    check_not_archived(item)\n    recipient','    recipient',1),
 ('unshare no freeze',S,'    check_not_archived(item)\n    removed','    removed',1),
 ('PUT no lock',I,'    item = session.get(Item, id, with_for_update={"key_share": True})\n    if not item:\n        raise HTTPException(status_code=404, detail="Item not found")\n    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in','    item = session.get(Item, id)\n    if not item:\n        raise HTTPException(status_code=404, detail="Item not found")\n    access = crud.get_item_access(session=session, user=current_user, item=item)\n    if access not in',1),
 ('share no lock',S,'id, lock=True)\n    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    check','id)\n    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    check',1),
 ('unshare no lock',S,'id, lock=True)\n    # Without','id)\n    # Without',1),
 ('editor may archive',I,'    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item_archived','    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail="Not enough permissions")\n    item = crud.set_item_archived',1),
 ('rearchive restamps',C,'if archived != (db_item.archived_at is not None):','if True:',1),
 ('no event',C,'            action=ItemAction.archived if archived else ItemAction.restored,\n        )\n','            action=ItemAction.changed,\n        )\n',1),
 ('lists include archived',I,'[is_archived if archived else ~is_archived]','[is_archived] if archived else []',1),
 ('archive param ignored',I,'[is_archived if archived else ~is_archived]','[~is_archived]',1),
 ('count unfiltered',I,'select(Item).where(*filters)' if False else 'select(func.count()).select_from(Item).where(*filters)','select(func.count()).select_from(Item).where(*filters[1:])',1),
 ('downgrade keeps events',M,'    op.execute("DELETE FROM itemevent WHERE action IN (\'archived\', \'restored\')")\n','',1),
]
for name,f,a,b,n in muts:
    s=open(f).read(); assert a in s,(name)
    open(f,'w').write(s.replace(a,b,n))
    try:
        r=subprocess.run('pytest -q tests/api/routes/test_item_archive.py',shell=True,capture_output=True,text=True)
        print(name,'->',r.stdout.strip().splitlines()[-1])
    finally:
        open(f,'w').write(s)
P
python /tmp/mut.py; git diff --stat; pytest -q 2>&1 | tail -1
````
<details><summary>result, 1882 chars</summary>

````
PUT no freeze -> 2 failed, 13 passed, 34 warnings in 25.08s
share no freeze -> 2 failed, 13 passed, 34 warnings in 22.99s
unshare no freeze -> 2 failed, 13 passed, 34 warnings in 24.28s
PUT no lock -> 1 failed, 14 passed, 34 warnings in 24.00s
share no lock -> 1 failed, 14 passed, 34 warnings in 27.51s
unshare no lock -> 1 failed, 14 passed, 34 warnings in 27.71s
editor may archive -> 3 failed, 12 passed, 34 warnings in 30.20s
rearchive restamps -> 1 failed, 14 passed, 34 warnings in 29.72s
no event -> 1 failed, 14 passed, 34 warnings in 26.63s
lists include archived -> 1 failed, 14 passed, 34 warnings in 27.34s
archive param ignored -> 1 failed, 14 passed, 34 warnings in 23.44s
count unfiltered -> 1 failed, 14 passed, 34 warnings in 18.09s
downgrade keeps events -> 1 failed, 14 passed, 34 warnings in 18.60s
 backend/app/api/deps.py                        | 14 +++++++-
 backend/app/api/routes/item_shares.py          | 13 +++++---
 backend/app/api/routes/items.py                | 45 +++++++++++++++++++++++---
 backend/app/crud.py                            | 20 ++++++++++++
 backend/app/models.py                          | 13 ++++++--
 backend/tests/api/routes/test_items_sharing.py |  6 ++--
 backend/tests/api/test_api_rules.py            |  2 ++
 specgraph/graph.json                           | 35 ++++++++++++++++++++
 specgraph/nodes/behaviors/ITEM-05.json         |  6 ++--
 specgraph/nodes/behaviors/ITEM-06.json         |  2 +-
 specgraph/nodes/behaviors/ITEM-07.json         |  2 +-
 specgraph/nodes/behaviors/MANAGE-06.json       |  2 +-
 specgraph/nodes/data-models/DM-EVENT.json      |  2 +-
 specgraph/nodes/domain/DOM-ACCESS.json         |  2 +-
 specgraph/nodes/features/PRODUCT.json          |  3 +-
 specgraph/nodes/policies/POL-HISTORY.json      |  9 +++---
 16 files changed, 148 insertions(+), 28 deletions(-)
143 passed, 202 warnings in 42.06s
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- minor. Tried `ursus show DATA-01 HIST-02`; `show` takes a single id (`context` takes several). Wanted the same form for both. Ran it in a loop.
- minor, guess. The request does not say whether account deletion may still remove that account's shares on archived items ("nothing about it can be changed"). Decided it may (refusing would block account deletion); recorded in POL-ARCHIVE.
- minor, guess. "nothing about it can be changed" against the existing right to remove one's own share (MANAGE-06): decided it is refused too.
EOF
ursus context ARCH-01 ARCH-02 ARCH-03 DM-ARCHIVE POL-ARCHIVE POL-OWNER --checks; ursus context ARCH-01 ARCH-02 ARCH-03 DM-ARCHIVE; ursus check --strict; ursus fmt --check && echo fmt-ok; grep -rn "permission_changed, unshared\b" specgraph/nodes | head
````
<details><summary>result, 10488 chars</summary>

````
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or owner_only'
  for ARCH-01
  - owner and superuser can do both; edit, view and strangers get 403 and nothing changes; unknown item 404
  - repeating either keeps archived_at and adds no history entry
  - each change records one entry naming who did it
cd backend && pytest tests/api/routes/test_item_archive.py -k lists
  for ARCH-02
  - without scope, scope=shared and scope=all: data and count leave out archived items, for users and superusers
  - with archived=true the same three hold only archived items the caller's listing covers, with a count of all of them
  - a restored item is listed again
cd backend && pytest tests/api/routes/test_item_archive.py -k migration
  for ARCH-03
  - upgrading keeps existing items with archived_at null
  - downgrading removes the column and the archived/restored entries, keeping other entries and the items
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or cannot_be_set'
  for DM-ARCHIVE
  - archived_at is null on a new item and cannot be set by creating or updating
cd backend && pytest tests/api/routes/test_item_archive.py
  for POL-ARCHIVE
  - every operation on one item that changes something, except restore, archive and deleting the item, answers 409 on an archived item, operations added later included
  - owner, superuser, editor and viewer can still open the item, its history and (owner, superuser) its shares
  - a change waiting for an archiving in progress is refused
  - deleting an account ends its shares on archived items and records unshared
cd backend && pytest tests/api/routes/test_item_archive.py -k 'owner_only or editor'
  for POL-OWNER
  - every operation on one item that changes something, except PUT and removing one's own share, refuses an edit user with 403, operations added later included
  - the fields a PUT can set are exactly title and description
cd backend && pytest tests/api/routes/test_item_history.py tests/api/routes/test_item_archive.py
  for POL-HISTORY
cd backend && pytest tests/api/routes/test_names.py
  for POL-NAMES
cd backend && pytest tests/api/test_api_rules.py
  for POL-NEW-API
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
# ARCH-01 [behavior]: Owner archives and restores an item

When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item's archi
... [7988 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend && for k in 'archive_and_restore or owner_only' lists migration 'archive_and_restore or cannot_be_set' 'owner_only or editor'; do pytest -q tests/api/routes/test_item_archive.py -k "$k" 2>&1 | tail -1; done; cd ..; git add -A && git commit -q -F - <<'EOF'
Add archiving and restoring of items

Owners and superusers can archive and restore items. Archived items are
left out of every item listing unless ?archived=true is asked for, can
still be opened by address, and are frozen until restored (409 "Item is
archived"); deleting stays possible. Editors may only change title and
description.

Open decisions:
- Account deletion still removes that account's shares on archived items, recorded as unshared; alternative: keep them or refuse the deletion (POL-ARCHIVE).
- Recipients cannot remove their own share on an archived item. Old MANAGE-06: "a user with a view or edit share calls DELETE ..."; new: "... share on an item that is not archived ..."; DOM-ACCESS adds "(not on an archived item)" (POL-ARCHIVE, MANAGE-06, DOM-ACCESS).
- DOM-ACCESS old "edit may read and change", new "edit may read and change the content, title and description" (POL-OWNER).
- A request on an archived item gets 409 even if it would change nothing, after 404/403 and before other checks; alternative: let no-ops pass (POL-ARCHIVE).
- Archiving and restoring are history events "archived" and "restored"; repeats record nothing and keep archived_at (POL-HISTORY, ARCH-01).
- The history and share list of an archived item stay readable by those who could read them (POL-ARCHIVE).
- The archive is ordered like other lists, not by archived_at (ARCH-02).
- Reverting the migration deletes archived/restored history entries, which older code cannot show (ARCH-03).
EOF
ursus sync --code backend/app backend/tests; git status --short; git log --stat --oneline -1 | tail -3; ursus affected --since HEAD~1 | head -30
````
<details><summary>result, 1321 chars</summary>

````
3 passed, 12 deselected, 11 warnings in 3.04s
1 passed, 14 deselected, 8 warnings in 1.04s
1 passed, 14 deselected, 4 warnings in 6.71s
4 passed, 11 deselected, 13 warnings in 6.04s
3 passed, 12 deselected, 12 warnings in 6.76s
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-HISTORY.json          |   9 +-
 specgraph/nodes/policies/POL-OWNER.json            |  25 ++
 25 files changed, 826 insertions(+), 28 deletions(-)
Changed: DOM-ACCESS, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, POL-HISTORY, DM-EVENT, ARCHIVE, POL-OWNER, POL-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03
Changed, but not in what they say: PRODUCT

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-02	Items that exist already start with an empty history	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 20 nodes
POL-HISTORY	An item's history is complete	binds 26 nodes
POL-OWNER	Editors work on content, everything else is the owner's	binds 26 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 26 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**19. Bash** 
````
rm /tmp/g.sh /tmp/c.py /tmp/mut.py; git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Items can now be archived and restored, in one commit. All 143 tests pass.

**What I built**
- `POST /items/{id}/archive` and `/restore` for the owner and superusers. Both return the item, and repeating either changes nothing.
- A new `archived_at` field on items, with a migration.
- Archived items are left out of every item list and count. `GET /items/?archived=true` shows only the archived ones, with any `scope`.
- Archived items can still be opened by their address. Editing, sharing and removing shares give 409 `Item is archived`; restoring and deleting still work. This also holds when a change arrives while the item is being archived.
- The spec graph has two new rules that apply to the whole product: archived items are hidden and frozen, and editors may only change title and description. Tests check both against every non-GET route on a single item, including routes added later.

**What I decided for you**
- **Deleting an account** still removes that person's shares on archived items. Otherwise archived items would block account deletion.
- **Removing your own share** is refused on an archived item, because you said nothing about it can be changed.
- **No-op changes** to an archived item also get 409. Permission errors (403) and unknown items (404) take precedence.
- **History:** archiving and restoring appear as `archived` and `restored` entries. The history and share list of an archived item stay readable to those who could read them before.
- **Order:** the archive is sorted by creation date, like other lists, not by when items were archived.
- **Rolling back the migration** deletes the `archived` and `restored` history entries, because the older code would fail on them.

**Checks**

| Check | Result |
|---|---|
| `pytest` (full suite) | 143 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check` | no pending changes |
| `ursus check --strict`, `fmt --check`, `sync` | ok |

I also broke 13 parts of the code on purpose, such as the freeze checks, row locks, list filters and permissions. The new tests failed every time.

**Good to know**
- The new migration test creates and drops a temporary database, so the database user running tests needs permission to create databases.
- I changed two existing tests: the superuser list count now excludes archived items, and the two new POST routes are listed as creating nothing, so they answer 200.
- The frontend and its generated client are unchanged, since this was backend only.

The work log is in `/work/handoff/worklog.md`.
