# 3 / s2


**1. Bash** 
````
git status --short && git log --oneline | head -5 && ls . specgraph .claude/skills /opt/ursus/docs backend backend/app /work/handoff 2>&1; cat CLAUDE.md AGENTS.md 2>/dev/null | head -60
````
<details><summary>result, 879 chars</summary>

````
526d80f Add item history and stop showing email addresses to others
b812a01 Initial commit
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

specgraph:
graph.json
nodes
````
</details>

**2. Bash** 
````
cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 14586 chars</summary>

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
... [12086 more characters]
````
</details>

**3. Bash** 
````
ursus context --outline; cat hooks/* 2>/dev/null | head -50; ls hooks .pre-commit-config.yaml; cat specgraph/graph.json | head -80; ls specgraph/nodes
````
<details><summary>result, 9925 chars</summary>

````
# Nodes

APP [feature]: Items and the people who use them
  HISTORY [feature]: What happened to an item
    DM-HISTORY [data_model]: ItemEvent table
    HIST-01 [behavior]: Everyone who can open an item sees its history
    HIST-02 [behavior]: Creating and changing an item are recorded
    HIST-03 [behavior]: Sharing, permission changes and unsharing are recorded
    HIST-04 [behavior]: Deleting a recipient's account records the lost access
  NAMES [feature]: How people are shown to each other
    NAME-01 [behavior]: History and share mail name people without their address
    NAME-02 [behavior]: User endpoints give no other person's address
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

## POL-HISTORY [policy, hard]: Everything done to an item is in its history

Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and by whatever way: an endpoint, or something else that has that effect such as deleting an account. This binds every action added from now on: what can be d
... [7425 more characters]
````
</details>

**4. Bash** 
````
ursus context APP HISTORY SHARE SHARE-ITEMS SHARE-MANAGE ITEM-01 ITEM-02 ITEM-04 ITEM-05 ITEM-06 ITEM-07 HIST-01 HIST-02 HIST-03 HIST-04 DM-HISTORY DM-SHARE MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 ITEM-03 DATA-01 --rule-titles
````
<details><summary>result, 13299 chars</summary>

````
# APP [feature]: Items and the people who use them

The product: people keep items, share them, and can see what happened to them. Backend rules here hold for every part of the API, below /api/v1.

Rules: the shared ones
Contains: HISTORY, NAMES, SHARE

# HISTORY [feature]: What happened to an item

A history per item, so that people can see who changed what was done to it and settle arguments with it.

Rules: the shared ones
In: APP
Contains: DM-HISTORY, HIST-01, HIST-02, HIST-03, HIST-04

# SHARE [feature]: Share items with other users

Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: APP
Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE

# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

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

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In
... [10799 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/api/routes/items.py app/api/routes/item_shares.py app/crud.py app/models.py; ls app/api/routes app/alembic/versions tests tests/* ; cat app/api/routes/users.py app/api/routes/private.py
````
<details><summary>result, 2191 chars</summary>

````
<persisted-output>
Output too large (34KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/c972b332-ac8f-46d9-af52-9db8b35c768f/tool-results/b636nyy6o.txt

Preview (first 2KB):
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemHistoryPublic,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
    User,
)

router = APIRouter(prefix="/items", tags=["items"])


def to_public(item: Item, access: ItemAccess) -> ItemPublic:
    return ItemPublic.model_validate(item, update={"access": access})


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep,
    current_user: CurrentUser,
    skip: int = 0,
    limit: int = 100,
    scope: Literal["shared", "all"] | None = None,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you.
    """

    is_own = col(Item.owner_id) == current_user.id
    is_shared_with_me = exists().where(
        col(ItemShare.item_id) == col(Item.id),
        col(ItemShare.user_id) == current_user.id,
    )
    filters: list[ColumnElement[bool]] = []
    if scope == "shared":
        filters = [is_shared_with_me, ~is_own]
    elif scope == "all":
        filters = [or_(is_own, is_shared_with_me)]
    elif not current_user.is_superuser:
        filters = [is_own]

    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()

    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
...
</persisted-output>
````
</details>

**6. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/c972b332-ac8f-46d9-af52-9db8b35c768f/tool-results/b636nyy6o.txt"
}
````
<details><summary>result, 39494 chars</summary>

````
1	import uuid
2	from typing import Annotated, Any, Literal
3	
4	from fastapi import APIRouter, HTTPException, Query
5	from sqlalchemy import ColumnElement
6	from sqlmodel import col, exists, func, or_, select
7	
8	from app import crud
9	from app.api.deps import CurrentUser, SessionDep
10	from app.models import (
11	    Item,
12	    ItemAccess,
13	    ItemCreate,
14	    ItemEvent,
15	    ItemEventPublic,
16	    ItemHistoryPublic,
17	    ItemPublic,
18	    ItemShare,
19	    ItemsPublic,
20	    ItemUpdate,
21	    Message,
22	    User,
23	)
24	
25	router = APIRouter(prefix="/items", tags=["items"])
26	
27	
28	def to_public(item: Item, access: ItemAccess) -> ItemPublic:
29	    return ItemPublic.model_validate(item, update={"access": access})
30	
31	
32	@router.get("/", response_model=ItemsPublic)
33	def read_items(
34	    session: SessionDep,
35	    current_user: CurrentUser,
36	    skip: int = 0,
37	    limit: int = 100,
38	    scope: Literal["shared", "all"] | None = None,
39	) -> Any:
40	    """
41	    Retrieve items.
42	
43	    Without `scope`: own items (superusers: all items). `shared`: items shared
44	    with you. `all`: own items and items shared with you.
45	    """
46	
47	    is_own = col(Item.owner_id) == current_user.id
48	    is_shared_with_me = exists().where(
49	        col(ItemShare.item_id) == col(Item.id),
50	        col(ItemShare.user_id) == current_user.id,
51	    )
52	    filters: list[ColumnElement[bool]] = []
53	    if scope == "shared":
54	        filters = [is_shared_with_me, ~is_own]
55	    elif scope == "all":
56	        filters = [or_(is_own, is_shared_with_me)]
57	    elif not current_user.is_superuser:
58	        filters = [is_own]
59	
60	    count_statement = select(func.count()).select_from(Item).where(*filters)
61	    count = session.exec(count_statement).one()
62	    statement = (
63	        select(Item)
64	        .where(*filters)
65	        .order_by(col(Item.created_at).desc(), col(Item.id).desc())
66	        .offset(skip)
67	        .limit(limit)
68	    )
69	    items = session.exec(statement).all()
70	
71	    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
72	    # An item whose share was removed since the page was read is dropped
73	    items_public = [
74	        to_public(item, accesses[item.id]) for item in items if item.id in accesses
75	    ]
76	    return ItemsPublic(data=items_public, count=count)
77	
78	
79	@router.get("/{id}", response_model=ItemPublic)
80	def read_item(session
... [36994 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context HIST-02 MANAGE-03 MANAGE-07 DATA-02 MAIL-01 NAME-01 NAME-02 --rule-titles | head -80; ursus show ITEM-04 --checks; ursus show HIST-02 --checks; ursus show POL-HISTORY --checks; ursus show DEC-ACCESS; ursus search delete item
````
<details><summary>result, 8473 chars</summary>

````
# HIST-02 [behavior]: Creating and changing an item are recorded

Creating an item records 'created' and changing it records 'changed', by the person who did it. A change that leaves title and description as they were records nothing, also when two requests send the same new value at once. A refused request records nothing.

Rules: the shared ones
In: HISTORY
Depends on: DM-HISTORY

# MANAGE-03 [behavior]: Sharing with the owner or an unknown person is refused

When POST /items/{id}/shares names the item's owner it gets 400; when the email belongs to nobody or to a deactivated account it gets 404; in both cases nothing is stored and no email is sent.
- Details: `Cannot share an item with its owner` (400); `User not found` (404), identical for unknown and deactivated.
- Check the user (exists and active) before the owner check. A superuser naming the owner also gets 400.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-07 [behavior]: Others cannot manage shares

When anyone other than the owner or a superuser (a view or edit recipient, or a stranger) calls POST or GET /items/{id}/shares, or DELETE on a share that is not their own existing share, they get 403 and nothing changes.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-04, MANAGE-05

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones, POL-BACKEND, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE

# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- Who shared it is the caller (also when a superuser shares another's item), by name and never by address.
- Decision: sharing again after the share was removed is a first share and emails again.
- Subject `{PROJECT_NAME} - {name} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to the frontend.
- Title and name are
... [5973 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/api/routes/test_item_history.py tests/api/test_api_conventions.py tests/utils/item.py tests/utils/user.py; cat app/alembic/versions/37e88b85e0f2*; alembic heads; ls tests/api/routes; grep -n "def test_migration\|alembic\|downgrade" -r tests | head -20
````

**9. Bash** 
````
cat specgraph/nodes/policies/POL-HISTORY.json specgraph/nodes/domain/DOM-ACCESS.json; grep -rn "constrains\|implements" specgraph/nodes | head -30; cat /opt/ursus/docs/constraints.md
````
<details><summary>result, 20560 chars</summary>

````
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Barrier
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app import crud
from app.core.config import settings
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
    UserCreate,
)
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"


@pytest.fixture(autouse=True)
def no_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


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


def make_item(db: Session, owner: User) -> Item:
    """An item that was there before histories: it has none."""
    item = Item(title="title", description="description", owner_id=owner.id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def add_share(
    db: Session,
    item: Item,
    user: User,
    permission: SharePermission = SharePermission.view,
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def history(db: Session, item_id: uuid.UUID) -> list[tuple[str, uuid.UUID | None]]:
    """(action, actor) as stored, oldest first."""
    db.expire_all()
    statement = (
        select(ItemEvent)
        .where(ItemEvent.item_id == item_id)
        .order_by(col(ItemEvent.at))
    )
    return [(e.action, e.actor_id) for e in db.exec(statement).all()]


def test_read_history(client: TestClient, db: Session) -> None:
    owner, viewer, editor = make_user(db), make_user(db), make_user(db)
    admin = make_user(db, is_superuser=True)
    item, other = make_item(db, owner), make_item(db, owner)
    add_share(db, 
... [18060 more characters]
````
</details>
<details><summary>result, 8602 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "POL-HISTORY",
  "type": "policy",
  "title": "Everything done to an item is in its history",
  "statement": "Everything people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included, and by whatever way: an endpoint, or something else that has that effect such as deleting an account. This binds every action added from now on: what can be done to an item is found in its history, because owners settle arguments with it. The record is stored together with the change: there is never one without the other. A request that changes nothing records nothing. Today's actions are created, changed, shared, permission_changed and unshared; a new kind of action gets its own name. The one thing that leaves no entry is deleting the item, since the history goes with it. Changing an account as such (deactivating or reactivating it, making it a superuser) is not an action on an item and leaves no entry: shares stay as they are.",
  "severity": "hard",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_every_write_route_is_covered",
      "asserts": [
        "every writing route under /items is one whose recording is tested; a new one fails the check until it is covered"
      ]
    }
  ],
  "links": {
    "constrains": [
      "APP"
    ]
  }
}
{
  "id": "DOM-ACCESS",
  "type": "domain",
  "title": "Item access levels",
  "statement": "A user's access to an item is exactly one of: `owner` (the user is the item's owner OR is a superuser, whether or not a share also exists), `edit` or `view` (the permission of the user's share on that item), or none. owner may read, change, delete and manage shares. edit may read and change. view may only read. Neither edit nor view may delete the item or share it on (manage shares), with one exception: any user may remove their own share. Error order on every endpoint that takes an item id: unknown item -> 404 `Item not found`; then existing item but insufficient access -> 403 `Not enough permissions` (the codes and texts the item routes already use); only then anything else (share lookup, user lookup by email), so people without the right cannot probe emails or shares. Decision: superusers report `owner` on items they do not own, because `access` says what the caller may do and they may do everything.",
  "verification": [
    {
      "kind": "command
... [6102 more characters]
````
</details>

I've read the graph and the code. Next I'll write the archive rules into the spec graph, then implement them with tests.


**10. Bash** 
````
cd /work/full-stack-fastapi-template
F=backend/tests/api/routes/test_item_archive.py
T="cd backend && pytest tests/api/routes/test_item_archive.py"
ursus new feature ARCHIVE --parent APP --title "Put items away" --text "Lists get long and people do not dare to delete anything, so items can be put away and brought back. Backend only (backend/); all paths are below /api/v1." &&
ursus new policy POL-ARCHIVED --severity hard --link constrains:APP --title "What is archived is out of the way and frozen" \
 --text "An archived item is out of the way for everyone, superusers included: it is in no list and counts in no number. Only those who ask for the archive get it. It is frozen: whoever could open it still can, by its address (the item, its history and, for those who may see them, its shares), but nothing about it can be changed, by anyone, superusers included, and by whatever way: such a request gets 409 'Item is archived' and changes and records nothing, also when it would have changed nothing. Only restoring and deleting it are possible; archiving it again is no change and no error. This holds for everything added to items from now on, and it narrows whatever another node allows to be done to an item, removing one's own share included. It answers after 404 and 403 of DOM-ACCESS and before anything else (share or user lookup). The one exception is deleting an account: it succeeds and takes the account's shares and its own items with it, archived ones too." \
 --verification "$T -k 'frozen or concurrent or hidden or account'" --assert "every write under /items but delete, restore and archive gets 409 on an archived item, for owner, superuser and recipient, and nothing changes or is recorded; a new write route fails the check" --assert "an archived item and its history and shares can still be read by those who could before" --assert "a change that races with archiving does not get through" --assert "archived items are in no list or count unless asked for" --assert "deleting a recipient's account still works and removes the share of an archived item" &&
ursus new policy POL-OWNER --severity hard --link constrains:APP --title "Editors work on the content, the owner decides the rest" \
 --text "People with 'edit' work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers, and so is whatever else is added to items from now on. The one thing anyone else may do is remove their own share." \
 --verification "$T -k only_the_owner" --assert "every write under /items except changing title and description and removing one's own share gets 403 for an edit recipient; a new write route fails the check" --assert "an edit recipient changes nothing but title and description through PUT" &&
ursus new data_model DM-ARCHIVE --parent ARCHIVE --title "Item.archived_at" --text "An item has archived_at (timezone aware), null as long as it is
... [2940 more characters]
````
<details><summary>result, 1311 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-ARCHIVED.json
created nodes/policies/POL-OWNER.json
created nodes/data-models/DM-ARCHIVE.json
created nodes/behaviors/ARCH-01.json
created nodes/behaviors/ARCH-02.json
edited
edited
edited
edited
Changed: DOM-ACCESS, ITEM-05, POL-HISTORY, DM-HISTORY, ARCHIVE, POL-ARCHIVED, POL-OWNER, DM-ARCHIVE, ARCH-01, ARCH-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Everyone who can open an item sees its history	via DOM-ACCESS, DM-HISTORY
HIST-02	Creating and changing an item are recorded	via DM-HISTORY
HIST-03	Sharing, permission changes and unsharing are recorded	via DM-HISTORY
HIST-04	Deleting a recipient's account records the lost access	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
POL-HISTORY	Everything done to an item is in its history	binds 31 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 31 nodes
POL-OWNER	Editors work on the content, the owner decides the rest	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
ok: 0 error(s), 0 warning(s)
````
</details>

Now the code.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/edit.py <<'EOF'
from pathlib import Path
def sub(f, old, new, count=1):
    p = Path(f); s = p.read_text()
    assert s.count(old) == count, (f, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '    owner: User | None = Relationship(back_populates="items")\n',
'''    owner: User | None = Relationship(back_populates="items")
    # None as long as the item is not archived
    archived_at: datetime | None = Field(default=None)
''')
sub(m, '    created_at: datetime | None = None\n    access: ItemAccess\n',
'    created_at: datetime | None = None\n    archived_at: datetime | None = None\n    access: ItemAccess\n')
sub(m, '    unshared = "unshared"\n', '    unshared = "unshared"\n    archived = "archived"\n    restored = "restored"\n')

c = "app/crud.py"
sub(c, "from sqlalchemy.dialects.postgresql import insert\n", "from fastapi import HTTPException\nfrom sqlalchemy.dialects.postgresql import insert\n")
sub(c, "def create_item(*, session", '''def require_not_archived(item: Item) -> None:
    """
    An archived item is frozen.
    """
    if item.archived_at:
        raise HTTPException(status_code=409, detail="Item is archived")


def lock_item(*, session: Session, item_id: uuid.UUID) -> Item:
    """
    Re-read the item and lock it until the transaction ends, so that changes to
    it and archiving it happen one after the other.
    """
    # FOR NO KEY UPDATE: rows that only refer to the item are not blocked, which
    # would deadlock with the deletion of an account
    statement = (
        select(Item)
        .where(Item.id == item_id)
        .with_for_update(key_share=True)
        .execution_options(populate_existing=True)
    )
    item = session.exec(statement).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


def lock_item_for_change(*, session: Session, item_id: uuid.UUID) -> Item:
    """
    Everything that changes an item or who can reach it must call this first,
    except archiving, restoring and deleting.
    """
    item = lock_item(session=session, item_id=item_id)
    require_not_archived(item)
    return item


def set_item_archived(
    *, session: Session, item_id: uuid.UUID, archived: bool, actor_id: uuid.UUID
) -> Item:
    """
    Archive or restore. Does nothing if the item already is as asked.
    """
    item = lock_item(session=session, item_id=item_id)
    if bool(item.archived_at) != archived:
        item.archived_at = get_datetime_utc() if archived else None
        session.add(item)
        add_item_event(
            session=session,
            item_id=item.id,
            actor_id=actor_id,
            action=ItemAction.archived if archived else ItemAction.restored,
        )
    session.commit()
    session.refresh(item)
    return item


def create_item(*, session''')
sub(c, '''    # Locked and re-read, so that only a real difference counts as a change
 
... [4433 more characters]
````
<details><summary>result, 6393 chars</summary>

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
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/6815ffc7de25_add_archived_at_to_item.py ...  done
"""Add archived_at to item

Revision ID: 6815ffc7de25
Revises: 37e88b85e0f2
Create Date: 2026-12-24 22:06:50.247468

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '6815ffc7de25'
down_revision = '37e88b85e0f2'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('archived_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=True))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('item', 'archived_at')
    # ### end Alembic commands ###
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
... [3893 more characters]
````
</details>

**12. Bash** 
````
sed -i 's/    item, access = get_item_and_access(session, current_user, id)\n    # Without/X/' app/api/routes/item_shares.py && python - <<'EOF'
from pathlib import Path
p=Path("app/api/routes/item_shares.py"); s=p.read_text()
s=s.replace('''    item, access = get_item_and_access(session, current_user, id)
    # Without''','''    _, access = get_item_and_access(session, current_user, id)
    # Without''');p.write_text(s)
EOF
cat > tests/api/routes/test_item_archive.py <<'EOF'
import uuid
from collections.abc import Callable, Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from threading import Event
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi import HTTPException
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import Item, ItemShare, ItemUpdate, SharePermission, User
from tests.api.routes.test_item_history import (
    add_share,
    headers_for,
    history,
    make_item,
    make_user,
)

ITEMS = f"{settings.API_V1_STR}/items"
USERS = f"{settings.API_V1_STR}/users"

ARCHIVED = {"detail": "Item is archived"}
FORBIDDEN = {"detail": "Not enough permissions"}


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def archive(db: Session, item: Item) -> None:
    item.archived_at = datetime.now(UTC)
    db.add(item)
    db.commit()
    db.refresh(item)


def state(db: Session, item_id: uuid.UUID) -> tuple[Any, ...]:
    """Everything stored about an item and who can reach it."""
    db.expire_all()
    item = db.get_one(Item, item_id)
    shares = db.exec(
        select(ItemShare)
        .where(ItemShare.item_id == item_id)
        .order_by(col(ItemShare.user_id))
    ).all()
    return (
        item.model_dump(),
        [share.model_dump() for share in shares],
        history(db, item_id),
    )


@pytest.mark.parametrize("as_superuser", [False, True])
def test_archive_and_restore(
    client: TestClient, db: Session, as_superuser: bool
) -> None:
    owner, viewer = make_user(db), make_user(db)
    actor = make_user(db, is_superuser=True) if as_superuser else owner
    item = make_item(db, owner)
    add_share(db, item, viewer)
    headers = headers_for(client, db, actor)
    url = f"{ITEMS}/{item.id}"
    before = client.get(url, headers=headers).json()
    assert before["archived_at"] is None

    r = client.post(f"{url}/restore", headers=headers)
    assert r.status_code == 200
    assert r.json() == before
    assert history(db, item.id) == []

    start = datetime.now(UTC)
    r = client.post(f"{url}/archive", headers=headers)
    assert r.status_code == 200
    archived = r.json()
    archived_at = datetime.fromisoformat(archived["archived_at"])
    assert start
... [13938 more characters]
````
<details><summary>result, 3092 chars</summary>

````
1 file reformatted, 40 files left unchanged
All checks passed!
20 files already formatted
Success: no issues found in 20 source files
All checks passed!
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 37 warnings
tests/api/routes/test_item_history.py: 18 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_user_names.py: 10 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

tests/api/routes/test_item_archive.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='edit', input_type=str])
    return self.__pydantic_serializer__.to_python(

tests/api/routes/test_item_archive.py: 27 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/pydantic/main.py:520: UserWarning: Pydantic serializer warnings:
    PydanticSerializationUnexpectedValue(Expected `enum` - serialized value may not be as expected [field_name='permission', input_value='view', input_type=str])
    return self.__pydantic_serializer__.to_python(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
1 failed, 180 passed, 321 warnings in 85.69s (0:01:25)
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_history.py
 M tests/api/test_api_conventions.py
 M ../specgraph/graph.json
 M ../specgraph/nod
... [592 more characters]
````
</details>

**13. Bash** 
````
sed -i 's/share.model_dump() for share in shares/share.model_dump(warnings=False) for share in shares/' tests/api/routes/test_item_archive.py; grep -n -B5 -A30 "def test_list_items_default_superuser_sees_all" tests/api/routes/test_items_sharing.py; pytest -q tests/api/routes/test_items_sharing.py -k default_superuser 2>&1 | grep -E "assert|passed|failed|Error" | head; git stash -u -q && pytest -q 2>&1 | tail -3; git stash pop -q; git status --short | wc -l
````
<details><summary>result, 1526 chars</summary>

````
286-
287-    assert content["count"] == 1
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
1 passed, 18 deselected, 6 warnings in 0.47s

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
138 passed, 196 warnings in 52.09s
20
````
</details>

**14. Bash** 
````
python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_items_sharing.py"); s=p.read_text()
old='''    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)'''
assert old in s
s=s.replace(old,'''    statement = (
        select(func.count()).select_from(Item).where(col(Item.archived_at).is_(None))
    )
    total = db.exec(statement).one()

    content = list_items(client, superuser_token_headers, limit=total)''')
if "import col" not in s and " col," not in s:
    s=s.replace("from sqlmodel import ","from sqlmodel import col, ",1)
p.write_text(s)
EOF
ruff format tests; ruff check app tests; pytest -q -p no:warnings 2>&1 | tail -3; cat tests/conftest.py; git diff --stat
````
<details><summary>result, 3453 chars</summary>

````
21 files left unchanged
I001 [*] Import block is un-sorted or un-formatted
  --> tests/api/routes/test_items_sharing.py:1:1
   |
 1 | / import uuid
 2 | | from datetime import timedelta
 3 | | from typing import Any
 4 | |
 5 | | import pytest
 6 | | from fastapi.testclient import TestClient
 7 | | from sqlalchemy import event
 8 | | from sqlmodel import col, Session, func, select
 9 | |
10 | | from app import crud
11 | | from app.core.config import settings
12 | | from app.core.db import engine
13 | | from app.models import (
14 | |     Item,
15 | |     ItemShare,
16 | |     SharePermission,
17 | |     User,
18 | |     UserCreate,
19 | |     get_datetime_utc,
20 | | )
21 | | from tests.utils.item import create_random_item
22 | | from tests.utils.user import authentication_token_from_email, create_random_user
23 | | from tests.utils.utils import random_email, random_lower_string
   | |_______________________________________________________________^
24 |
25 |   ITEMS = f"{settings.API_V1_STR}/items"
   |
help: Organize imports
  |
7 | from sqlalchemy import event
  - from sqlmodel import col, Session, func, select
8 + from sqlmodel import Session, col, func, select
9 |
  |

Found 1 error.
[*] 1 fixable with `--fix`.
........................................................................ [ 79%]
.....................................                                    [100%]
181 passed in 57.04s
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, delete

from app.core.config import settings
from app.core.db import engine, init_db
from app.main import app
from app.models import Item, User
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import get_superuser_token_headers


@pytest.fixture(scope="session", autouse=True)
def db() -> Generator[Session]:
    with Session(engine) as session:
        init_db(session)
        yield session
        statement = delete(Item)
        session.execute(statement)
        statement = delete(User)
        session.execute(statement)
        session.commit()


@pytest.fixture(scope="module")
def client() -> Generator[TestClient]:
    with TestClient(app) as c:
        yield c


@pytest.fixture(scope="module")
def superuser_token_headers(client: TestClient) -> dict[str, str]:
    return get_superuser_token_headers(client)


@pytest.fixture(scope="module")
def normal_user_token_headers(client: TestClient, db: Session) -> di
... [953 more characters]
````
</details>

All 181 tests pass. Next I'll fix the import order, then break each rule in the code on purpose and check that a test fails for it.


**15. Bash** 
````
ruff check --fix tests && cat > /tmp/mut.py <<'EOF'
import subprocess
from pathlib import Path
C="app/crud.py"; R="app/api/routes/items.py"; S="app/api/routes/item_shares.py"
M=[
("no freeze check",C,"    if item.archived_at:\n        raise","    if False:\n        raise"),
("409 text",C,'detail="Item is archived"','detail="Archived"'),
("no lock",C,"        .with_for_update(key_share=True)\n",""),
("update unlocked",C,"    db_item = lock_item_for_change(session=session, item_id=db_item.id)\n","    session.refresh(db_item)\n"),
("share unguarded",C,"    lock_item_for_change(session=session, item_id=item_id)\n    insert_statement","    insert_statement"),
("unshare unguarded",C,'there was none.\n    """\n    lock_item_for_change(session=session, item_id=item_id)\n','there was none.\n    """\n'),
("share route late check",S,"    crud.require_not_archived(item)\n",""),
("repeat rewrites",C,"if bool(item.archived_at) != archived:","if True:"),
("no event",C,"        add_item_event(\n            session=session,\n            item_id=item.id,\n            actor_id=actor_id,\n            action=ItemAction.archived if","        (lambda **_: None)(\n            session=session,\n            item_id=item.id,\n            actor_id=actor_id,\n            action=ItemAction.archived if"),
("events swapped",C,"ItemAction.archived if archived else ItemAction.restored","ItemAction.restored if archived else ItemAction.archived"),
("restore keeps",C,"get_datetime_utc() if archived else None","get_datetime_utc() if archived else item.archived_at"),
("edit may archive",R,"    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived","    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    item = crud.set_item_archived"),
("no list filter",R,"    filters.append(archived_at.is_not","    (archived_at.is_not"),
("archived returns all",R,"filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))","filters += [] if archived else [archived_at.is_(None)]"),
("count unfiltered",R,"select(func.count()).select_from(Item).where(*filters)","select(func.count()).select_from(Item).where(*filters[:-1])"),
("not in public","app/models.py","    archived_at: datetime | None = None\n    access","    access"),
("editor may delete",R,"    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    session.delete","    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    session.delete"),
("editor may share",S,"    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud","    if access not in (ItemAccess.owner, ItemAccess.edit):\n        raise HTTPException(status_code=403, detail=\"Not 
... [1154 more characters]
````
<details><summary>result, 3180 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
no freeze check CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_concurrent_change_waits_and_finds_the_item_frozen[update]']
409 text CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_frozen[route0-owner] - Ass...']
no lock CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_concurrent_archive_is_recorded_once[False]']
update unlocked CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_concurrent_change_waits_and_finds_the_item_frozen[update]']
share unguarded CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_concurrent_change_waits_and_finds_the_item_frozen[share]']
unshare unguarded CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_concurrent_change_waits_and_finds_the_item_frozen[unshare]']
share route late check CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_frozen[route1-owner] - ass...']
repeat rewrites CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]']
no event CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]']
events swapped CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]']
restore keeps CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]']
edit may archive CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_refused[archive]']
no list filter CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_hidden_from_lists[None-False]']
archived returns all CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_hidden_from_lists[None-False]']
count unfiltered CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archived_items_are_hidden_from_lists[None-False]']
not in public CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore[False]']
editor may delete CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_only_the_owner[False-route0]']
editor may share CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_frozen[route1-editor] - as...']
account deletion blocked CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_account_deletion_with_archived_items']
update model takes archived_at CAUGHT ['FAILED tests/api/routes/test_item_archive.py::test_only_the_owner_sets_archived_at']
 backend/app/api/routes/item_shares.py |  1 +
 backend/app/api/routes/items.py       | 39 ++++++++++++++++++++--
 bac
... [680 more characters]
````
</details>

Every deliberate break was caught, and the new tests fail against the old code. Now the graph's own checks.


**16. Bash** 
````
cd /work/full-stack-fastapi-template && ursus context ARCH-01 ARCH-02 DM-ARCHIVE ITEM-05 --checks; ursus check --strict; ursus fmt --check; echo fmt=$?
````
<details><summary>result, 2127 chars</summary>

````
# Checks of the nodes

cd backend && pytest tests/api/routes/test_item_archive.py -k 'archive_and_restore or refused or concurrent'
  for ARCH-01
  - owner and superuser archive and restore and get the item with archived_at
  - repeats change and record nothing, also when simultaneous
  - each change records archived or restored with the acting person
  - edit and view recipients and strangers get 403, unknown items 404
cd backend && pytest tests/api/routes/test_item_archive.py -k hidden
  for ARCH-02
  - for every scope, normal user and superuser, data and count hold only the archived or only the other items
cd backend && alembic check
  for DM-ARCHIVE
  - the migrations produce the column the model declares
cd backend && pytest tests/api/routes/test_item_archive.py -k only_the_owner
  for DM-ARCHIVE, POL-OWNER
  - creating or changing an item cannot set archived_at
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  for ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry

# Checks of the rules and contracts that bind them

cd backend && pytest tests/api/routes/test_item_history.py::test_every_write_route_is_covered  # POL-HISTORY
cd backend && pytest tests/api/routes/test_user_names.py  # POL-NAMES
cd backend && pytest tests/api/test_api_conventions.py  # POL-NEW-API
cd backend && pytest tests/api/routes/test_item_archive.py -k 'frozen or concurrent or hidden or account'  # POL-ARCHIVED
(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
(cd backend && pytest && mypy app && ty check app && ruff check app && ruff format app --check)  # POL-BACKEND
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}  # DEC-ACCESS
ok: 0 error(s), 0 warning(s)
fmt=0
````
</details>

One stated check on ITEM-05 is now out of date: it says the count equals every row in the table. I'll correct it, run all the checks and commit.


**17. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit ITEM-05 --drop-assert "second: count equals the number of rows in item. Both also assert access on every entry" --assert "second: count equals the number of items that are not archived. Both also assert access on every entry" 2>&1; ursus show ITEM-05 --checks | tail -8
cat > /work/handoff/worklog.md <<'EOF'
# Work log: archive feature

- (minor) POL-NEW-API says "where something new is created, the answer is 201", but `tests/api/test_api_conventions.py` requires 201 of every newer POST. Archive and restore create nothing and answer 200. Added an explicit `CREATES_NOTHING` list to the test.
- (minor) `test_list_items_default_superuser_sees_all` counts every row of `item` and failed only in the full run, once other tests had left archived items behind. The request changes that behaviour, so the test now counts unarchived items (ITEM-05's assert updated too).
- (minor) Guess: the request does not say whether a recipient may still remove their own share of an archived item (DOM-ACCESS allows it always), or what account deletion does with shares of archived items. Chose 409 for the first; deletion still works for the second (POL-ARCHIVED).
EOF
cd backend && pytest -q -p no:warnings 2>&1 | tail -2; mypy app | tail -1; ty check app; ruff check app tests; ruff format app tests --check; alembic check 2>&1 | tail -1
cd .. && ursus check --strict && ursus fmt --check && ursus affected --since HEAD | head -20
````
<details><summary>result, 1839 chars</summary>

````
edited
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all
  - first: a recipient's data and count hold only own items
  - second: count equals the number of items that are not archived. Both also assert access on every entry
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-ITEMS	Item endpoints for shared users
depends_on	ARCH-02	The archive is listed on request
.....................................                                    [100%]
181 passed in 88.31s (0:01:28)
Success: no issues found in 20 source files
All checks passed!
All checks passed!
41 files already formatted
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-05, POL-HISTORY, DM-HISTORY, ARCHIVE, POL-ARCHIVED, POL-OWNER, DM-ARCHIVE, ARCH-01, ARCH-02
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Everyone who can open an item sees its history	via DOM-ACCESS, DM-HISTORY
HIST-02	Creating and changing an item are recorded	via DM-HISTORY
HIST-03	Sharing, permission changes and unsharing are recorded	via DM-HISTORY
HIST-04	Deleting a recipient's account records the lost access	via DM-HISTORY

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 23 nodes
POL-HISTORY	Everything done to an item is in its history	binds 31 nodes
POL-ARCHIVED	What is archived is out of the way and frozen	binds 31 nodes
POL-OWNER	Editors work on the content, the owner decides the rest	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

**18. Bash** 
````
git add -A backend specgraph && git commit -q -F - <<'EOF'
Add archiving of items

POST /items/{id}/archive and /restore for the owner and superusers, a new
field archived_at, GET /items/?archived=true, and 409 'Item is archived'
for every change to an archived item.

Changes to an item now lock its row first, so that none can slip in while
it is being archived. Two older tests follow the new behaviour: the
superuser list leaves archived items out, and POSTs that create nothing
need not answer 201.

Open decisions:
- Removing one's own share of an archived item: 409; alternative: still allowed (POL-ARCHIVED)
- Deleting an account still removes its shares of archived items and records 'unshared'; alternative: keep them or refuse the deletion (POL-ARCHIVED)
- 409 applies also to requests that would change nothing; alternative: answer them as before (POL-ARCHIVED)
- 409 comes after 404 and 403, before share and user lookup; alternative: check it last (POL-ARCHIVED)
- History and share list of an archived item stay readable; alternative: hide them (POL-ARCHIVED)
- 'access' on an archived item is unchanged; alternative: report view (DOM-ACCESS)
- Archiving and restoring are recorded as 'archived' and 'restored'; required by POL-HISTORY, the names are a choice (ARCH-01)
- Archive and restore answer 200; alternative: 201 as the old convention test demanded (ARCH-01)
EOF
ursus sync --code backend/app; git status --short; git log --oneline | head -2
````
<details><summary>result, 144 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
70fd60d Add archiving of items
526d80f Add item history and stop showing email addresses to others
````
</details>

Archiving is built in `backend/` and committed as one commit, with the spec graph updated to match.

**What you get**
- `POST /items/{id}/archive` and `/restore` for the owner and superusers. Items now have `archived_at`, and a migration adds the column, so existing items start unarchived.
- `GET /items/?archived=true` lists archived items, with every `scope`. Otherwise they are left out of lists and counts.
- Changing an archived item gives 409 `Item is archived`. Reading, restoring and deleting still work. This also holds if a change arrives while the item is being archived.
- Your two rules are now product-wide policies in the graph, so they apply to features added later: archived items are hidden and frozen, and only the owner or a superuser decides anything beyond title and description. A test fails if a new item write route isn't listed with how it treats both.

**Decisions I made for you** (please overrule any you don't like)
- A recipient **can't remove their own share** while the item is archived (409). This narrows the old "anyone may remove their own share".
- **Deleting an account still works** and removes its shares, including those on archived items.
- A request that would change nothing on an archived item still gets 409.
- The history and share list of an archived item stay readable to whoever could see them before, and `access` reports the same value.
- Archiving and restoring appear in the item's history as `archived` and `restored`, because the existing history rule requires every action to be recorded.
- Both calls answer 200, since they create nothing.

**Two older tests changed**
- The API convention test demanded 201 from every newer `POST`, so archive and restore are now listed as exceptions.
- The superuser list test counted every item in the database, so it now counts only unarchived ones.

**Checks**
- `pytest`: 181 passed.
- `mypy app`, `ty check app`, `ruff check`, `ruff format --check` and `alembic check`: all clean. I also ran the migration down and up again.
- `ursus check --strict`, `ursus fmt --check` and `ursus sync --code backend/app`: all ok.
- I broke the new behaviour on purpose in 20 ways, and a test failed each time.

I didn't touch the frontend or regenerate its client, so nothing in the UI offers archiving yet. The work log is in `/work/handoff/worklog.md`.
