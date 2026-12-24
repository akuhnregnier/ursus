# 1 / s2


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls && ls specgraph specgraph/nodes .claude/skills /work/handoff backend backend/app backend/tests /opt/ursus/docs; cat CLAUDE.md AGENTS.md 2>/dev/null
````
<details><summary>result (error), 1030 chars</summary>

````
Exit code 1
c84e932 Add item history and stop showing other people's email addresses
bcd42bf Initial commit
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
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ursus --help
````
<details><summary>result, 16824 chars</summary>

````
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and dependency policies before writing your own code. The graph can turn out silent or wrong:
    - **Silent on something a user, a caller or another node could notice** (an edge case, an error behaviour, a dependency versus own code): ask the person. If nobody can answer, choose, and write the choice into the graph (step 5).
    - **
... [14324 more characters]
````
</details>

**3. Bash** 
````
ursus context --outline
````
<details><summary>result, 7796 chars</summary>

````
# Nodes

APP [feature]: The product
  HISTORY [feature]: Item history
    DEC-EVENTS [decision]: History is written by the crud function that makes the change
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing is recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
  NAMES [feature]: How people are named
    NAME-01 [behavior]: User responses name people without their address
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

## POL-BACKEND [policy, hard]: Backend conventions

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated fronten
... [5296 more characters]
````
</details>

**4. Bash** 
````
cat backend/app/models.py backend/app/api/routes/items.py backend/app/api/deps.py backend/app/crud.py; ls backend/app/api/routes backend/app/alembic/versions backend/tests/api/routes backend/tests/utils; ls .github hooks; cat hooks/* | head -60; cat .pre-commit-config.yaml
````
<details><summary>result, 25826 chars</summary>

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


# Properties to return via API, id is always required.
# Build it with crud.to_user_public, which decides what the viewer may see.
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only the account's own holder gets the address (or whoever just sent it)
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


# Properties t
... [23326 more characters]
````
</details>

**5. Bash** 
````
ursus context ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07
````
<details><summary>result, 13408 chars</summary>

````
# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.

Rules: the shared ones
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the caller has a share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.
- `scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.
- Decision: scope means the same for superusers as for everyone (only real shares count
... [10908 more characters]
````
</details>

**6. Bash** 
````
ursus context HIST-01 HIST-02 HIST-03 HIST-04 DM-EVENT DM-SHARE DATA-01 DATA-02 MAIL-01 NAME-01 --rule-titles; ursus context HIST-02 --checks; cat /opt/ursus/docs/node-types.md /opt/ursus/docs/edge-types.md
````
<details><summary>result, 23964 chars</summary>

````
# HIST-01 [behavior]: Read an item's history

When somebody who can open an item calls GET /items/{id}/history, they get {data, count} with its entries newest first, each {action, by, at}: `by` is the name of the person as it is now, `at` the time with its zone. `skip` (default 0) and `limit` (default 100, at most 100) page it; count is the total.
- Unknown item 404, no access 403, as DOM-ACCESS orders them; negative skip or limit is 422.

Rules: the shared ones, DEC-EVENTS
In: HISTORY
Implements: DOM-ACCESS
Depends on: DM-EVENT

# HIST-02 [behavior]: Creating and changing an item is recorded

When an item is created it gets a `created` entry; when its title or description is changed it gets a `changed` entry, by the person who did it. Saving values equal to the stored ones records nothing.

Rules: the shared ones, DEC-EVENTS
In: HISTORY
Depends on: DM-EVENT

# HIST-03 [behavior]: Sharing is recorded

A first share records `shared`, a different permission on an existing share records `permission_changed`, and ending a share records `unshared`, whether the owner, a superuser or the recipient does it. Repeating a share with the same permission records nothing.

Rules: the shared ones, DEC-EVENTS
In: HISTORY
Depends on: DM-EVENT, MANAGE-06

# HIST-04 [behavior]: Deleting an account records the shares it ends

When an account is deleted, by its holder or by a superuser, every item shared with it gets an `unshared` entry by whoever deleted it (`Former member` when that was the holder). Entries the account made stay and read `Former member`.

Rules: the shared ones, DEC-EVENTS
In: HISTORY
Depends on: DATA-02, DM-EVENT

# DM-EVENT [data_model]: ItemEvent table

Table `itemevent`: id; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ondelete SET NULL, nullable, indexed); action (`ItemAction`: created, changed, shared, permission_changed, unshared); at (timezone aware, not null). No ORM relationships. The name of the actor is not stored: it follows the account. A new migration only creates this table, so items that existed before start with an empty history; its history goes with the item.

Rules: the shared ones, DEC-EVENTS
In: HISTORY

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) store
... [21464 more characters]
````
</details>

**7. Bash** 
````
cat backend/app/api/routes/item_shares.py backend/app/api/routes/users.py backend/app/api/routes/private.py; cat backend/app/alembic/versions/5f1c*.py; cat backend/tests/api/routes/test_item_history.py backend/tests/utils/item.py backend/tests/utils/user.py backend/tests/conftest.py; grep -rn "Item\b" backend/app --include=*.py | grep -v "models.py\|crud.py\|routes/items" 
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (29.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tool-results/bnk87lswo.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tool-results/bnk87lswo.txt"
}
````
<details><summary>result, 34006 chars</summary>

````
1	import logging
2	import uuid
3	from typing import Any
4	
5	from fastapi import APIRouter, BackgroundTasks, HTTPException
6	from sqlmodel import col, func, select
7	
8	from app import crud
9	from app.api.deps import CurrentUser, SessionDep
10	from app.core.config import settings
11	from app.models import (
12	    Item,
13	    ItemAccess,
14	    ItemShare,
15	    ItemShareCreate,
16	    ItemSharePublic,
17	    ItemSharesPublic,
18	    Message,
19	    User,
20	)
21	from app.utils import generate_item_shared_email, send_email
22	
23	logger = logging.getLogger(__name__)
24	
25	router = APIRouter(prefix="/items", tags=["items"])
26	
27	
28	def get_item_and_access(
29	    session: SessionDep, current_user: User, id: uuid.UUID
30	) -> tuple[Item, ItemAccess | None]:
31	    item = session.get(Item, id)
32	    if not item:
33	        raise HTTPException(status_code=404, detail="Item not found")
34	    access = crud.get_item_access(session=session, user=current_user, item=item)
35	    return item, access
36	
37	
38	def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
39	    """
40	    Send the share notification. Runs in the background and never raises.
41	    """
42	    try:
43	        email_data = generate_item_shared_email(
44	            email_to=email_to, item_title=item_title, shared_by=shared_by
45	        )
46	        send_email(
47	            email_to=email_to,
48	            subject=email_data.subject,
49	            html_content=email_data.html_content,
50	        )
51	    except Exception:
52	        logger.exception("Could not send the item shared email")
53	
54	
55	@router.post("/{id}/shares", response_model=ItemSharePublic)
56	def create_item_share(
57	    *,
58	    session: SessionDep,
59	    current_user: CurrentUser,
60	    id: uuid.UUID,
61	    share_in: ItemShareCreate,
62	    background_tasks: BackgroundTasks,
63	) -> Any:
64	    """
65	    Share an item with a user, or change the permission of an existing share.
66	    """
67	    item, access = get_item_and_access(session, current_user, id)
68	    if access != ItemAccess.owner:
69	        raise HTTPException(status_code=403, detail="Not enough permissions")
70	    recipient = crud.get_user_by_email(session=session, email=share_in.email)
71	    if not recipient or not recipient.is_active:
72	        raise HTTPException(status_code=404, detail="User not found")
73	    if recipient.id == item.owner_id:
74	        raise HTTPException(
75	            status_code=4
... [31506 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/specgraph && cat graph.json | head -40; for i in APP HISTORY SHARE; do echo "== $i"; ursus show $i; done; ursus show DOM-ACCESS DEC-ACCESS DEC-EVENTS POL-HISTORY; ursus show DM-EVENT --json; ursus edit --help; ursus new --help | tail -15
````
<details><summary>result, 9602 chars</summary>

````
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
== APP
# APP [feature]: The product

Users keep items and share them. Backend in backend/; all paths are below /api/v1.
--- links out:
contains	HISTORY	Item history
contains	NAMES	How people are named
contains	SHARE	Share items with other users
--- linked from:
constrains	POL-BACKEND	Backend conventions
constrains	POL-HISTORY	An item's history is complete
constrains	POL-NAMES	Nobody is shown another person's email address
constrains	POL-NEWAPI	New parts of the API: at most 100 per list, 201 for creation
== HISTORY
# HISTORY [feature]: Item history

What happened to an item, and who did it.
--- links out:
contains	DEC-EVENTS	History is written by the crud function that makes the change
contains	DM-EVENT	ItemEvent table
contains	HIST-01	Read an item's history
contains	HIST-02	Creating and changing an item is recorded
contains	HIST-03	Sharing is recorded
contains	HIST-04	Deleting an account records the shares it ends
--- linked from:
constrains	DEC-EVENTS	History is written by the crud function that makes the change
contains	APP	The product
== SHARE
# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.
--- links out:
contains	SHARE-DATA	Share storage
contains	SHARE-ITEMS	Item endpoints for shared users
contains	SHARE-MAIL	Share notification email
contains	SHARE-MANAGE	Share management endpoints
--- linked from:
constrains	DEC-EVENTS	History is written by the crud function that makes the change
constrains	DOM-ACCESS	Item access levels
contains	APP	The product
# DOM-ACCESS [d
... [7102 more characters]
````
</details>

I've read the graph and the code. Next I'm writing the spec nodes for archiving, then the code and tests.


**10. Bash** 
````
cd /work/full-stack-fastapi-template && set -e
T="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus edit DOM-ACCESS \
 --replace "owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share." "owner may read, change, delete and manage shares. edit may read, and work on the content of the item, that is its title and description. view may only read. Everything else about an item (whether it is put away, who gets to see it, who is in charge of it, and whatever else is added to items) is changed only by owner access, that is the owner and superusers. So neither edit nor view may archive or restore the item, delete it or share it on (manage shares), with one exception: any user may remove their own share."
ursus unlink DOM-ACCESS constrains SHARE
ursus link DOM-ACCESS constrains APP

ursus new feature ARCHIVE --parent APP --title "Archive" --description "People put items away instead of deleting them, and bring them back."
ursus new policy POL-ARCHIVE --title "An archived item is out of the way and frozen" --severity hard \
 --statement "An item is archived while its \`archived_at\` is set. What is archived is out of the way, for everyone, superusers included: it is in no list of items and counts in no number; only who asks for the archive (\`GET /items/?archived=true\`) gets it. It is frozen: whoever could open it still can, by its address (the item, its shares and its history), but nothing about it can be changed, by anyone, superusers included, neither its content nor who can reach it nor anything added to items later. Such a request is answered with 409 \`Item is archived\`, after the 404 and 403 checks and before anything else is looked up. Only restoring and deleting it are possible. Deleting an account is not a change to an item: it still ends that account's shares, those on archived items too, and removes the items it owns." \
 --verification "$T" --assert "archived items are in no list of items and in no count without archived=true" --assert "every change to an archived item is 409 Item is archived, superusers included, and changes nothing"
ursus link POL-ARCHIVE constrains APP

ursus new data_model DM-ARCHIVE --parent ARCHIVE --title "Item.archived_at" \
 --statement "\`Item\` has \`archived_at\` (timezone aware, nullable), null while the item is not archived. Every returned item includes it. A new migration only adds the column, so items that existed before are not archived." \
 --verification "cd backend && alembic upgrade head && alembic check && alembic downgrade 5f1c2a9d7b34 && alembic upgrade head && pytest tests/api/routes/test_item_archive.py -k archive_and_restore" \
 --assert "the migration matches the model and is reversible" --assert "a new item has archived_at null"

ursus new behavior ARCH-01 --parent ARCHIVE --title "Owner archives and restores an 
... [4277 more characters]
````
<details><summary>result, 6510 chars</summary>

````
edited
unlinked
linked
created nodes/features/ARCHIVE.json
created nodes/policies/POL-ARCHIVE.json
linked
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
created nodes/behaviors/HIST-05.json
edited
edited
linked
linked
edited
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-02, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, DM-EVENT, DEC-EVENTS, ARCHIVE, POL-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, HIST-05
Changed, but not in what they say: DEC-ACCESS, APP, HISTORY

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-03	Sharing is recorded	via MANAGE-06, DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
DEC-EVENTS	History is written by the crud function that makes the change	binds 23 nodes
POL-ARCHIVE	An archived item is out of the way and frozen	binds 25 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
# ARCH-01 [behavior]: Owner archives and restores an item

When the owner or a superuser calls POST /items/{id}/archive or POST /items/{id}/restore, the item is archived or no longer archived, and the answer is 200 with the item.
- Archiving an archived item (archived_at keeps its first value) or restoring one that is not archived changes nothing and is no error.
- Unknown item 404, anyone else (edit, view, stranger) 403, as DOM-ACCESS orders them.

Rules: the shared ones, DEC-ACCESS
In: ARCHIVE
Implements: DOM-ACCESS
Depends on: DM-ARCHIVE

# ARCH-02 [behavior]: Lists show either the archive or the rest

When GET /items/ is called, data and count cover only items that are not archived; with archived=true they cover only the archived ones instead.
- archived combines with every scope (none, shared, all), with the same visibility, order and paging.

Rules: the shared ones, DEC-ACCESS
In: ARCHIVE
Depends on: DM-ARCHIVE

# ARCH-03 [behavior]: An archived item cannot be changed

When somebody with the right to do so changes an archived item or its shares (PUT /items/{id}, POST or DELETE on its shares), the answer is 409 `Item is archived` and 
... [4010 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
import re
def sub(path, old, new, count=1):
    s = open(path).read()
    assert s.count(old) == count, (path, old, s.count(old))
    open(path, "w").write(s.replace(old, new))

m = "app/models.py"
sub(m, '''    owner: User | None = Relationship(back_populates="items")
''', '''    owner: User | None = Relationship(back_populates="items")
    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(
        default=None, sa_type=DateTime(timezone=True)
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
    archived_at: datetime | None = None
    access: ItemAccess
''')

c = "app/crud.py"
sub(c, '''from sqlalchemy.dialects.postgresql import insert
''', '''from fastapi import HTTPException
from sqlalchemy.dialects.postgresql import insert
''')
sub(c, '''    # Locked and re-read, so that "did anything change" is decided on current values
    session.refresh(db_item, with_for_update=True)
''', '''    # Locked and re-read, so that "did anything change" is decided on current values
    session.refresh(db_item, with_for_update=ITEM_LOCK)
    ensure_not_archived(db_item)
''')
sub(c, '''def update_item(
''', '''# FOR NO KEY UPDATE: writers of one item take turns, while rows referring to it
# (the history entries of an account deletion) can still be added
ITEM_LOCK = {"key_share": True}


def ensure_not_archived(item: Item) -> None:
    """
    Refuse to change an archived item or who can reach it.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


def lock_unarchived_item(*, session: Session, item_id: uuid.UUID) -> None:
    """
    Keep the item from being archived until the transaction ends.

    Every write to an item or its shares goes through this or ensure_not_archived
    on a locked item.
    """
    item = session.get(
        Item, item_id, with_for_update=ITEM_LOCK, populate_existing=True
    )
    if item:
        ensure_not_archived(item)


def set_item_archived(
    *, session: Session, db_item: Item, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore the item. Nothing happens if it already is as asked.
    """
    session.refresh(db_item, with_for_update=ITEM_LOCK)
    if (db_item.archived_at is not None) != archived:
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


def update_item(
''')
sub(c, '''        .returning(
... [17399 more characters]
````
<details><summary>result (error), 7552 chars</summary>

````
Exit code 1
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade 5f1c2a9d7b34 -> 8d3e6b1f4a20, Add archived_at to Item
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
No new upgrade operations detected.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.war
... [5052 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend && ruff format app tests/api/routes/test_item_archive.py; grep -n "default_superuser_sees_all" -B3 -A30 tests/api/routes/test_items_sharing.py
````
<details><summary>result, 1373 chars</summary>

````
3 files reformatted, 18 files left unchanged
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
312-    ]
313-    for item in shared:
314-        share_item(db, item, user, SharePermission.view)
315-    for _ in range(2):
316-        own = make_item(db, user)
317-        # Own items are not shared with their owner, even given a stray row
318-        share_item(db, own, user, SharePermission.view)
319-    make_item(db, other)
320-    headers = headers_for(client, db, user)
321-
````
</details>

**13. Bash** 
````
python - <<'EOF'
p="tests/api/routes/test_items_sharing.py"
s=open(p).read()
old="""    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)
"""
assert s.count(old)==1
s=s.replace(old,"""    total = db.exec(
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    ).one()

    content = list_items(client, superuser_token_headers, limit=total)
""")
if "    col,\n" not in s and " col," not in s and "import col" not in s:
    s=s.replace("from sqlmodel import Session, ","from sqlmodel import Session, col, ",1)
open(p,"w").write(s)
EOF
grep -n "^from sqlmodel" tests/api/routes/test_items_sharing.py; ruff format tests/api/routes/test_items_sharing.py; ruff check app tests; ruff format app --check; mypy app; ty check app; pytest -q -p no:warnings 2>&1 | tail -3
cp -r app /tmp/appbak
mut() { # file old new label
 python - "$1" "$2" "$3" <<'EOF'
import sys
p,o,n=sys.argv[1:]
s=open(p).read(); assert o in s,(p,o); open(p,"w").write(s.replace(o,n,1))
EOF
 echo "== $4: $(pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | grep -E '^FAILED|passed|failed' | sed 's/tests.api.routes.test_item_archive.py:://' | cut -c1-70 | tr '\n' ' ')"
 cp /tmp/appbak/$5 $1; }
R=app/api/routes/items.py; C=app/crud.py; S=app/api/routes/item_shares.py
mut $R "filters.append(is_archived if archived else ~is_archived)" "filters.append(is_archived) if archived else None" nofilter api/routes/items.py
mut $R "count_statement = select(func.count()).select_from(Item).where(*filters)" "count_statement = select(func.count()).select_from(Item).where(*filters[:-1])" count api/routes/items.py
mut $R "if access != ItemAccess.owner:
        raise HTTPException(status_code=403, detail=\"Not enough permissions\")
    item = crud.set" "if access not in (ItemAccess.owner, ItemAccess.edit):
        raise HTTPException(status_code=403, detail=\"Not enough permissions\")
    item = crud.set" editor-may api/routes/items.py
mut $C "if (db_item.archived_at is not None) != archived:" "if True:" not-idempotent crud.py
mut $C "    ensure_not_archived(db_item)
" "" put-unguarded crud.py
mut $C "    lock_unarchived_item(session=session, item_id=item_id)
    while" "    while" share-unguarded crud.py
mut $C "    lock_unarchived_item(session=session, item_id=item_id)
    if session" "    if session" unshare-unguarded crud.py
mut $S "    crud.ensure_not_archived(item)
" "" route-order api/routes/item_shares.py
mut $C "action=ItemAction.archived if archived else ItemAction.restored," "action=ItemAction.changed," history crud.py
mut $C "    for (item_id,) in session.exec(statement).all():" "    for (item_id,) in []:" account crud.py
git status --short; diff -r app /tmp/appbak -x __pycache__ && echo restored
````
<details><summary>result, 1382 chars</summary>

````
8:from sqlmodel import Session, col, func, select
1 file left unchanged
All checks passed!
20 files already formatted
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 54%]
............................................................             [100%]
132 passed in 46.71s
== nofilter: FAILED test_lists_show_the_archive_or_the_rest 1 failed, 11 passed in 11.78s 
== count: FAILED test_lists_show_the_archive_or_the_rest 1 failed, 11 passed in 10.29s 
== editor-may: FAILED test_only_owner_and_superusers_may[archive] FAILED test_only_owner_and_superusers_may[restore] FAILED test_history_of_archiving - Ass... 3 failed, 9 passed in 10.79s 
== not-idempotent: FAILED test_archive_and_restore[False] FAILED test_archive_and_restore[True] FAILED test_history_of_archiving - Ass... 3 failed, 9 passed in 13.36s
Command did not complete within its 120s timeout and was moved to the background (ID: bqvjwr08v). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tasks/bqvjwr08v.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
````
</details>

**14. Bash** 
````
sleep 60; cat /tmp/claude-0/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tasks/bqvjwr08v.output; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,now()-query_start age,left(query,150) from pg_stat_activity where datname=current_database()"; ps aux | grep "[p]ytest" | head
````
<details><summary>result, 11757 chars</summary>

````
8:from sqlmodel import Session, col, func, select
1 file left unchanged
All checks passed!
20 files already formatted
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 54%]
............................................................             [100%]
132 passed in 46.71s
== nofilter: FAILED test_lists_show_the_archive_or_the_rest 1 failed, 11 passed in 11.78s 
== count: FAILED test_lists_show_the_archive_or_the_rest 1 failed, 11 passed in 10.29s 
== editor-may: FAILED test_only_owner_and_superusers_may[archive] FAILED test_only_owner_and_superusers_may[restore] FAILED test_history_of_archiving - Ass... 3 failed, 9 passed in 10.79s 
== not-idempotent: FAILED test_archive_and_restore[False] FAILED test_archive_and_restore[True] FAILED test_history_of_archiving - Ass... 3 failed, 9 passed in 13.36s 
== put-unguarded: FAILED test_an_archived_item_is_frozen FAILED test_writers_refuse_an_item_archived_meanwhile FAILED test_history_of_archiving - Ass... 3 failed, 9 passed in 11.31s 
== share-unguarded: FAILED test_writers_refuse_an_item_archived_meanwhile 1 failed, 11 passed in 8.39s 
== unshare-unguarded: FAILED test_an_archived_item_is_frozen FAILED test_writers_refuse_an_item_archived_meanwhile 2 failed, 10 passed in 12.26s 
== route-order: FAILED test_an_archived_item_is_frozen 1 failed, 11 passed in 10.50s 
== history: FAILED test_history_of_archiving - Ass... 1 failed, 11 passed in 11.10s 
  pid  |        state        | wait_event_type |       age       |                                                                          left                                                                          
-------+---------------------+-----------------+-----------------+--------------------------------------------------------------------------------------------------------------------------------------------------------
 18225 | idle                | Client          | 00:00:00.027064 | ROLLBACK
 18372 | idle in transaction | Client          | 00:00:00.026134 | SELECT "user".email AS user_email, "user".is_active AS user_is_active, "user".is_superuser AS user_is_superuser, "user".full_name AS user_full_name, "
 22163 | active              |                 | 00:00:00        | select pid,state,wait_event_type,now()-query_start age,left(query,150) from pg_stat_activity where datname=current_database()
(3 rows)

root       22369  0.0  0.0   5000  3696 ?        Ss   15:35   0
... [9257 more characters]
````
</details>

**15. Bash** 
````
sleep 30; tail -n 6 /tmp/claude-0/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tasks/bqvjwr08v.output; cd /work/full-stack-fastapi-template && git status --short; diff -r backend/app /tmp/appbak -x __pycache__ && echo restored
````
<details><summary>result, 1265 chars</summary>

````
?? ../specgraph/nodes/data-models/DM-ARCHIVE.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE.json
restored

[exited with code 0]
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_items_sharing.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ITEM-02.json
 M specgraph/nodes/behaviors/ITEM-05.json
 M specgraph/nodes/behaviors/ITEM-06.json
 M specgraph/nodes/behaviors/ITEM-07.json
 M specgraph/nodes/behaviors/MANAGE-06.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-EVENTS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/HISTORY.json
?? backend/app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
?? backend/tests/api/routes/test_item_archive.py
?? specgraph/nodes/behaviors/ARCH-01.json
?? specgraph/nodes/behaviors/ARCH-02.json
?? specgraph/nodes/behaviors/ARCH-03.json
?? specgraph/nodes/behaviors/HIST-05.json
?? specgraph/nodes/data-models/DM-ARCHIVE.json
?? specgraph/nodes/features/ARCHIVE.json
?? specgraph/nodes/policies/POL-ARCHIVE.json
restored
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend && grep "== account" /tmp/claude-0/-work-full-stack-fastapi-template/20c2a2bd-cccd-4da8-a87c-db0737b4d8d4/tasks/bqvjwr08v.output
python - <<'EOF'
p="tests/api/routes/test_item_archive.py"
s=open(p).read()
s=s.replace("""def test_deleting_an_account_ends""","""def test_writers_wait_for_a_running_archive(client: TestClient, db: Session) -> None:
    owner_user, owner = person(client, db)
    guest_user, _ = person(client, db)
    new_user, _ = person(client, db)
    item_id = new_item(client, owner)
    share(client, owner, item_id, guest_user)
    key, actor = uuid.UUID(item_id), owner_user.id

    def edit(session: Session) -> None:
        item = session.get(Item, key)
        assert item
        crud.update_item(
            session=session,
            db_item=item,
            item_in=ItemUpdate(title="x"),
            actor_id=actor,
        )

    def add_share(session: Session) -> None:
        crud.set_item_share(
            session=session,
            item_id=key,
            user_id=new_user.id,
            permission=SharePermission.view,
            actor_id=actor,
        )

    def end_share(session: Session) -> None:
        crud.remove_item_share(
            session=session, item_id=key, user_id=guest_user.id, actor_id=actor
        )

    def run(write: Callable[[Session], None]) -> None:
        with Session(engine) as session:
            write(session)

    for write in (edit, add_share, end_share):
        post(client, owner, item_id, "restore")
        with Session(engine) as archiving, ThreadPoolExecutor() as pool:
            item = archiving.get(Item, key, with_for_update=True)
            assert item
            item.archived_at = get_datetime_utc()
            archiving.add(item)
            archiving.flush()
            result = pool.submit(run, write)
            # Not decided before the archive is
            with pytest.raises(TimeoutError):
                result.result(timeout=0.5)
            archiving.commit()
            with pytest.raises(HTTPException) as refused:
                result.result(timeout=10)
            assert refused.value.status_code == 409

    assert get(client, owner, item_id)["title"] == "Tea"
    assert get(client, owner, f"{item_id}/shares")["count"] == 1


def test_deleting_an_account_ends""")
s=s.replace("from collections.abc import Callable, Generator\n","from collections.abc import Callable, Generator\nfrom concurrent.futures import ThreadPoolExecutor\n")
s=s.replace("from app.models import Item, ItemUpdate, SharePermission, User\n","""from app.models import (
    Item,
    ItemUpdate,
    SharePermission,
    User,
    get_datetime_utc,
)
""")
open(p,"w").write(s)
EOF
ruff format tests/api/routes/test_item_archive.py; ruff check tests; pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | tail -3
cp app/crud.py /tmp/crud.bak
for n in helper update; do
python - $n <<'EOF'
import sys
p="app/crud.py"; s=open(p).read()
if s
... [481 more characters]
````
<details><summary>result, 629 chars</summary>

````
== account: FAILED test_deleting_an_account_ends_its_share_on_an_archived_item 1 failed, 11 passed in 7.46s 
1 file left unchanged
All checks passed!
.............                                                            [100%]
13 passed in 12.66s
== helper
FAILED tests/api/routes/test_item_archive.py::test_writers_wait_for_a_running_archive
1 failed, 12 passed in 10.61s
== update
FAILED tests/api/routes/test_item_archive.py::test_writers_wait_for_a_running_archive
1 failed, 12 passed in 10.53s
 backend/app/crud.py | 52 +++++++++++++++++++++++++++++++++++++++++++++++++++-
 1 file changed, 51 insertions(+), 1 deletion(-)
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && ursus edit ARCH-01 --drop-verification test_item_archive --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or only_owner or unknown_item or put_cannot'" --assert "owner and superuser archive and restore and get the item" --assert "repeating changes nothing and keeps the first archived_at" --assert "edit, view and strangers get 403, an unknown item 404" --assert "editing with edit access cannot set archived_at" && ursus context DOM-ACCESS ITEM-05 --checks; ursus context ARCH-01 ARCH-02 ARCH-03 HIST-05 DM-ARCHIVE --checks
````
<details><summary>result, 3847 chars</summary>

````
edited
{"command":"pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py","cwd":"backend"}
  for DOM-ACCESS
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  for ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry
{"command":"pytest && mypy app && ty check app && ruff check app && ruff format app --check","cwd":"backend"}
  for POL-BACKEND
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
  for DEC-ACCESS
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py::test_names_follow_the_account tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  for POL-NAMES
cd backend && pytest tests/api/routes/test_item_history.py::test_history_paging_and_limit
  for POL-NEWAPI
cd backend && pytest tests/api/routes/test_item_history.py
  for POL-HISTORY, DEC-EVENTS
cd backend && pytest tests/api/routes/test_item_archive.py
  for POL-ARCHIVE
cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or only_owner or unknown_item or put_cannot'
  for ARCH-01
  - owner and superuser archive and restore and get the item
  - repeating changes nothing and keeps the first archived_at
  - edit, view and strangers get 403, an unknown item 404
  - editing with edit access cannot set archived_at
cd backend && pytest tests/api/routes/test_item_archive.py -k lists
  for ARCH-02
  - for each scope, superusers too, data and count hold exactly the one kind
cd backend && pytest tests/api/routes/test_item_archive.py -k 'frozen or writers or account'
  for ARCH-03
  - every change is 409 for owner, superuser and editor, with no mail and no history entry
  - 404 and 403 come first
  - the item and its shares and history stay readable
  - delete and restore work, and after restore changes work again
  - the writing functions refuse a stale object
  - deleting an account still ends its shares on archived items
cd backend && pytest tests/api/routes/test_item_archive.py -k history
  for HIST-05
  - one entry per real change, non
... [1347 more characters]
````
</details>

**18. Bash** 
````
ursus edit ARCH-02 --constraint "Decision: the archive is read at the address GET /items/, which the frontend depends on, so it pages like the rest of that list (POL-NEWAPI exception): no cap on limit." && ursus edit ARCH-01 --constraint "Decision: both answer 200, since nothing is created." && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Existing test `test_list_items_default_superuser_sees_all` counted every row in `item`, so it failed once
  other tests left archived items in the shared database. Changed it to count unarchived items (behaviour changed on purpose).
- (minor) Guess: POL-NEWAPI caps "new parts of the API" at 100 per list, but exempts the address GET /items. Unclear whether
  `?archived=true` is new. Read it literally (same address, no cap) and noted it on ARCH-02.
- (minor) Running my ten break-the-code checks in one call exceeded the 120 s tool timeout; it finished in the background.
EOF
ursus check --strict && ursus fmt --check && ursus affected --since HEAD | head -30
cd backend && alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && echo roundtrip ok && alembic check 2>&1 | tail -1 && pytest -q -p no:warnings 2>&1 | tail -3 && mypy app && ty check app && ruff check app tests && ruff format app --check && cd .. && typos specgraph backend 2>&1 | tail -3; git status --short | grep -v specgraph
````
<details><summary>result, 1673 chars</summary>

````
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-02, ITEM-05, ITEM-06, ITEM-07, MANAGE-06, DM-EVENT, DEC-EVENTS, ARCHIVE, POL-ARCHIVE, DM-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, HIST-05
Changed, but not in what they say: DEC-ACCESS, APP, HISTORY

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DOM-ACCESS, DM-EVENT
HIST-03	Sharing is recorded	via MANAGE-06, DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 25 nodes
DEC-EVENTS	History is written by the crud function that makes the change	binds 23 nodes
POL-ARCHIVE	An archived item is out of the way and frozen	binds 25 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
roundtrip ok
No new upgrade operations detected.
........................................................................ [ 54%]
.............................................................            [100%]
133 passed in 44.91s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
/bin/bash: line 21: typos: command not found
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_items_sharing.py
?? backend/app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
?? backend/tests/api/routes/test_item_archive.py
````
</details>

All checks pass. Now committing, then running the graph/code sync check.


**19. Bash** 
````
git add -A backend specgraph && git status --short && git commit -q -F - <<'EOF'
Add an archive for items

POST /items/{id}/archive and /restore for owner access, `archived_at` on
items, and GET /items/?archived=true. Archived items are left out of the
other lists and counts, and every change to them or their shares is 409
`Item is archived`; restoring and deleting stay possible. Archiving and
restoring are recorded in the item's history.

Changed rules: DOM-ACCESS now says that `edit` covers only title and
description (old: "edit may read and change") and binds the whole product
instead of only sharing. An existing test now counts unarchived items.

Open decisions:
- A recipient cannot remove their own share from an archived item (409); alternative: allow it, as DOM-ACCESS's self-removal exception did (ARCH-03, POL-ARCHIVE).
- Deleting an account still ends its shares on archived items and records it; alternative: keep them (POL-ARCHIVE).
- Archive and restore are recorded in the history as `archived`/`restored` (HIST-05).
- GET /items/?archived=true has no limit cap, like the rest of GET /items; alternative: at most 100 (ARCH-02).
- Archive and restore answer 200, nothing being created (ARCH-01).
EOF
ursus sync --code backend; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 1305 chars</summary>

````
A  backend/app/alembic/versions/8d3e6b1f4a20_add_item_archived_at.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/crud.py
M  backend/app/models.py
A  backend/tests/api/routes/test_item_archive.py
M  backend/tests/api/routes/test_items_sharing.py
M  specgraph/graph.json
A  specgraph/nodes/behaviors/ARCH-01.json
A  specgraph/nodes/behaviors/ARCH-02.json
A  specgraph/nodes/behaviors/ARCH-03.json
A  specgraph/nodes/behaviors/HIST-05.json
M  specgraph/nodes/behaviors/ITEM-02.json
M  specgraph/nodes/behaviors/ITEM-05.json
M  specgraph/nodes/behaviors/ITEM-06.json
M  specgraph/nodes/behaviors/ITEM-07.json
M  specgraph/nodes/behaviors/MANAGE-06.json
A  specgraph/nodes/data-models/DM-ARCHIVE.json
M  specgraph/nodes/data-models/DM-EVENT.json
M  specgraph/nodes/decisions/DEC-ACCESS.json
M  specgraph/nodes/decisions/DEC-EVENTS.json
M  specgraph/nodes/domain/DOM-ACCESS.json
M  specgraph/nodes/features/APP.json
A  specgraph/nodes/features/ARCHIVE.json
M  specgraph/nodes/features/HISTORY.json
A  specgraph/nodes/policies/POL-ARCHIVE.json
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/features/HISTORY.json              |   3 +-
 specgraph/nodes/policies/POL-ARCHIVE.json          |  22 ++
 26 files changed, 759 insertions(+), 17 deletions(-)
````
</details>

The archive is built in `backend/` and committed as one commit, together with the spec graph changes. All tests and checks I ran pass.

**What you get**
- `POST /items/{id}/archive` and `POST /items/{id}/restore` for the owner and superusers. Repeating either one changes nothing and is no error.
- Items have `archived_at`, added by a new migration. Existing items stay unarchived.
- Archived items are left out of every item list and count. `GET /items/?archived=true` returns only the archived ones and works with every `scope`.
- An archived item and its shares can't be changed (409 `Item is archived`), even by a request arriving while it is being archived. It can still be opened, restored and deleted.
- Archiving and restoring show up in the item's history, because the project's rules require every change to an item to be recorded there.
- Your owner-only rule is now written into the graph for the whole product, including things added to items later.

**Decisions I made for you**
- **Leaving a shared item:** someone an archived item is shared with can't remove their own share (409). Until now, anyone could always remove their own share. I read "nothing about it can be changed" as covering this.
- **Deleting an account:** it still ends that person's shares, including on archived items, and the history records it.
- **Archive list size:** `?archived=true` has no maximum `limit`, like the rest of `GET /items/`. The project limits new parts of the API to 100 per list but exempts this address. If the archive should count as new, that's a small change.
- **Status codes:** archive and restore answer 200, since nothing is created.

I also changed one existing test: it counted every item in the database, and now counts only unarchived ones.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 133 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check app tests`, `ruff format app --check` | clean |
| Migration downgrade and upgrade, `alembic check` | pass, no differences |
| `ursus check --strict`, `ursus fmt --check`, `ursus sync --code backend` | ok |
| Deliberately breaking the code (filters, permissions, 409 guards, locking, history) | a new test failed each time |
| `typos` | not run, it isn't installed |

The frontend is untouched and its API client was not regenerated, as the project's backend rules require. The work log is in `/work/handoff/worklog.md`.
