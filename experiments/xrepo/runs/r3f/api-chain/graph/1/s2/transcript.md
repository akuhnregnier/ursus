# 1 / s2


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls; ls specgraph specgraph/nodes .claude/skills /opt/ursus/docs /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 7176 chars</summary>

````
23686ee Add item history and stop showing other people's email addresses
ad85475 Initial commit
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
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built without the rules that bind it.
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rul
... [4676 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat .claude/skills/ursus-author/SKILL.md; ls hooks scripts; ls -R backend/app backend/tests
````
<details><summary>result, 17430 chars</summary>

````
# Nodes

APP [feature]: Items app: what people do with their items
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Read an item's history
    HIST-02 [behavior]: Creating and changing an item is recorded
    HIST-03 [behavior]: Sharing is recorded
    HIST-04 [behavior]: Deleting an account records the shares it ends
    HIST-05 [behavior]: The history goes with the item; migration
  NAMES [feature]: How people are shown to each other
    NAMES-01 [behavior]: A person's display name
    NAMES-02 [behavior]: User endpoints hide other people's addresses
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

## POL-NAMES [policy, hard]: Nobody sees another person's email address

Nobody is shown somebody else's email address, in any API response, mail or whatever is added later, superusers included. The one exception is the list of an item's shares (GET /items/{id}/shares), where the owner typed the address in. Wherever a person is named to others, it is their display name (NAMES-01). A response may
... [14930 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/items.py app/api/routes/item_shares.py
````
<details><summary>result, 25337 chars</summary>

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


# Properties to return via API, id is always required. Built only with
# crud.to_user_public, which decides whether the caller may see the address
class UserPublic(SQLModel):
    id: uuid.UUID
    email: EmailStr | None
    is_active: bool
    is_superuser: bool
    full_name: str | None
    name: str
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


# Prope
... [22837 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context HISTORY SHARE-ITEMS SHARE-MANAGE SHARE-DATA DM-EVENT HIST-05
````
<details><summary>result, 6390 chars</summary>

````
# HISTORY [feature]: What happened to an item

A history per item of who did what to it and when.

Rules: the shared ones, DEC-ACCESS
In: APP
Contains: DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, HIST-05

# SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: ITEM-01, ITEM-02, ITEM-03, ITEM-04, ITEM-05, ITEM-06, ITEM-07

# SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Rules: the shared ones, DEC-ACCESS
In: SHARE
Contains: MANAGE-01, MANAGE-02, MANAGE-03, MANAGE-04, MANAGE-05, MANAGE-06, MANAGE-07

# SHARE-DATA [feature]: Share storage

The share table, its migration and its lifetime.

Rules: the shared ones
In: SHARE
Contains: DATA-01, DATA-02, DM-SHARE

# DM-EVENT [data_model]: ItemEvent table

Table itemevent: one row per thing done to an item: id, item_id (rows go when the item goes, by database cascade), actor_id (the person who did it; kept as an empty reference when that account is deleted), action (created, changed, shared, permission_changed, unshared) and the time. No ORM relationships. A new Alembic revision after c7da77eb8a43 only creates and drops this table; items that exist already start with an empty history.

Rules: the shared ones, DEC-ACCESS
In: HISTORY

# HIST-05 [behavior]: The history goes with the item; migration

Deleting an item, directly or with its owner's account, deletes its history. The migration adds the history table to an existing database without adding events, and is reversible.

Rules: the shared ones, DEC-ACCESS
In: HISTORY
Depends on: DM-EVENT

# Binding: rules and contracts

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, em
... [3890 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/app/api/routes/users.py | head -150; cat backend/app/alembic/versions/a4f1c9d27b60_add_itemevent_table.py; cat backend/tests/api/routes/test_item_history.py | head -90; cat backend/tests/utils/item.py; cat .pre-commit-config.yaml
````
<details><summary>result, 11744 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Message,
    UpdatePassword,
    User,
    UserCreate,
    UserPublic,
    UserRegister,
    UsersPublic,
    UserUpdate,
    UserUpdateMe,
)
from app.utils import generate_new_account_email, send_email

router = APIRouter(prefix="/users", tags=["users"])


@router.get(
    "/",
    dependencies=[Depends(get_current_active_superuser)],
    response_model=UsersPublic,
)
def read_users(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [
        crud.to_user_public(user, viewer_id=current_user.id) for user in users
    ]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(*, session: SessionDep, user_in: UserCreate) -> Any:
    """
    Create new user.
    """
    user = crud.get_user_by_email(session=session, email=user_in.email)
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )

    user = crud.create_user(session=session, user_create=user_in)
    if settings.emails_enabled and user_in.email:
        email_data = generate_new_account_email(
            email_to=user_in.email, username=user_in.email, password=user_in.password
        )
        send_email(
            email_to=user_in.email,
            subject=email_data.subject,
            html_content=email_data.html_content,
        )
    return crud.to_user_public(user, sent_email=user_in.email)


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_b
... [9244 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context NAMES-01 ITEM-01 ITEM-02 ITEM-03 ITEM-04 ITEM-05 ITEM-06 ITEM-07 MANAGE-01 MANAGE-02 MANAGE-03 MANAGE-04 MANAGE-05 MANAGE-06 MANAGE-07 HIST-01 HIST-02 HIST-03 HIST-04 DATA-02 DM-SHARE --rule-titles; ursus show HIST-02 --checks
````
<details><summary>result, 13230 chars</summary>

````
# NAMES-01 [behavior]: A person's display name

Others see a person as their full name; if there is none (missing or only whitespace), the part of their email address before the @; and Former member when the account is deactivated or deleted.

Rules: the shared ones
In: NAMES

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-03 [behavior]: Shared users cannot delete the item

When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope is unchanged

When GET /items/ is called without `scope`, it returns what it did before this change: a normal user gets only their own items (not shared ones), a superuser gets all items, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- The only allowed differences are the added `access` field and, decision, a tie-break order by id desc after created_at desc (all scopes) so that pages are stable.

Rules: the shared ones, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the caller has a share o
... [10730 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/g.sh <<'EOF'
set -e
T=backend/tests/api/routes/test_item_archive.py
ursus new feature ARCHIVE --parent APP --title "Archive items" --text "People put items away instead of deleting them. Backend only (backend/)."
ursus new policy POL-OWNER --severity hard --title "Edit permission covers only title and description" \
  --text "People with edit work on the content of an item, that is its title and description. Everything else about it, whether it is put away, who gets to see it, who is in charge of it, is up to the owner and superusers. This holds for whatever else is added to items. The one exception: anyone may remove their own share (DOM-ACCESS)." \
  --verification "cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or editor or cannot_manage'" \
  --assert "edit and view users get 403 on archive and restore and nothing changes" --assert "PUT by an edit user cannot set archived_at or owner_id" --assert "edit users cannot manage other people's shares"
ursus new policy POL-ARCHIVE --severity hard --title "Archived items are out of the way and frozen" \
  --text "What is archived is out of the way, for everyone, superusers included: it is in no list of items and counts in no number, including lists and numbers added later. Only who asks for the archive gets it. Whoever could open an archived item still can, by its address. But nothing about it, including whatever is added to items later, can be changed by anyone, superusers included: a request to do so is answered 409 'Item is archived', whether or not it would have changed anything. Only restoring and deleting it are possible. Deleting an account is not a change to an item: it still ends that account's shares on archived items (DATA-02, HIST-04)." \
  --verification "cd backend && pytest tests/api/routes/test_item_archive.py -k 'listing or frozen or account'" \
  --assert "archived items are in no list and no count, except the archive" --assert "every change to an archived item is 409, superusers included" --assert "reading by address and deleting still work" --assert "account deletion still ends shares on archived items"
ursus link POL-OWNER constrains APP
ursus link POL-ARCHIVE constrains APP

ursus new behavior ARCH-01 --parent ARCHIVE --title "Archive and restore an item" \
  --text "When the owner or a superuser sends POST /items/{id}/archive or POST /items/{id}/restore, the answer is 200 with the item; edit and view users and strangers get 403, an unknown item 404. Items carry archived_at, the time they were archived and null otherwise; only these two requests set or clear it. Archiving an archived item or restoring one that is not changes nothing (archived_at keeps the first time) and is no error. Each real change is recorded in the history as archived or restored; of simultaneous equal requests only one records." \
  --link depends_on:DM-EVENT --link depends_on:ARCH-04 --constraint "A request that changes nothing recor
... [3753 more characters]
````
<details><summary>result, 3445 chars</summary>

````
created nodes/features/ARCHIVE.json
created nodes/policies/POL-OWNER.json
created nodes/policies/POL-ARCHIVE.json
linked
linked
created nodes/behaviors/ARCH-01.json
note: ARCH-01 depends_on ARCH-04: there is no node ARCH-04 yet. Create it, or `ursus unlink ARCH-01 depends_on ARCH-04`; until then `ursus check` fails
created nodes/behaviors/ARCH-02.json
created nodes/behaviors/ARCH-03.json
created nodes/behaviors/ARCH-04.json
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, ITEM-05, MANAGE-06, DM-EVENT, ARCHIVE, POL-OWNER, POL-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, ARCH-04
Changed, but not in what they say: APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	The history goes with the item; migration	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
POL-OWNER	Edit permission covers only title and description	binds 31 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains HISTORY, constrains SHARE)
ITEM-05 [behavior]: Listing without scope is unchanged (in SHARE-ITEMS, depends_on DM-SHARE)
MANAGE-06 [behavior]: Recipients can remove themselves (in SHARE-MANAGE, depends_on MANAGE-05)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
ARCHIVE [feature]: Archive items (in APP)
POL-OWNER [policy]: Edit permission covers only title and description (constrains APP)
POL-ARCHIVE [policy]: Archived items are out of the way and frozen (constrains APP)
ARCH-01 [behavior]: Archive and restore an item (in ARCHIVE, depends_on ARCH-04, depends_on DM-EVENT)
ARCH-02 [behavior]: Listing the archive (in ARCHIVE, depends_on ARCH-01, depends_on ITEM-05, depends_on ITEM-06, depends_on ITEM-07)
ARCH-03 [behavior]: An archived item refuses changes (in ARCHIVE, depends_on ARCH-01, depends_on MANAGE-01, depends_on MANAGE-05)
ARCH-04 [behavior]: Migration adds archived_at (in ARCHIVE)


... [945 more characters]
````
</details>

The spec graph now describes the archive. Next I'm linking the access rules to it, then writing the code and tests.


**8. Bash** 
````
for r in DOM-ACCESS DEC-ACCESS POL-BACKEND; do ursus link $r constrains ARCHIVE; done; ursus check --strict; ursus context --since HEAD --titles | tail -12
cd backend; python - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old); open(p,'w').write(s.replace(old,new,count))
m='app/models.py'
sub(m,"from pydantic import EmailStr\nfrom sqlmodel import Field, Relationship, SQLModel, String","from pydantic import EmailStr\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String")
sub(m,'''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    owner: User''','''        foreign_key="user.id", nullable=False, ondelete="CASCADE"
    )
    # Set while the item is archived, which freezes it
    archived_at: datetime | None = Field(
        default=None,
        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]
    )
    owner: User''')
sub(m,'    unshared = "unshared"\n','    unshared = "unshared"\n    archived = "archived"\n    restored = "restored"\n')
sub(m,'''    created_at: datetime | None = None
    access: ItemAccess''','''    created_at: datetime | None = None
    archived_at: datetime | None = None
    access: ItemAccess''')

c='app/crud.py'
sub(c,'''def create_item(''','''def get_item_for_change(*, session: Session, item_id: uuid.UUID) -> Item | None:
    """
    Load an item and lock it until the commit.

    Everything that changes an item loads it with this and then calls
    `require_not_archived`, so that archiving cannot happen in between.
    """
    return session.get(Item, item_id, with_for_update={"key_share": True})


def require_not_archived(item: Item) -> None:
    """
    Refuse a change to an archived item. Call it after the access check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


def set_item_archived(
    *, session: Session, item: Item, archived: bool, actor_id: uuid.UUID
) -> None:
    """
    Archive or restore an item loaded with `get_item_for_change`, and record it.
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


def create_item(''')
sub(c,"from sqlalchemy.dialects.postgresql import insert\n","from fastapi import HTTPException\nfrom sqlalchemy.dialects.postgresql import insert\n")

r='app/api/routes/items.py'
sub(r,'''    scope: Literal["shared", "all"] | None = None,
) -> Any:''','''    scope: Literal["shared", "all"] | None = None,
    archived: bool = False,
) -> Any:''')
sub(r,'''    with you. `all`: own items and items shared with you.
''','''    with you. `all`: own items and items shared with you. Archived items are
    lef
... [4301 more characters]
````
<details><summary>result, 3396 chars</summary>

````
linked
linked
linked
ok: 0 error(s), 0 warning(s)
- POL-BACKEND [policy]: Backend conventions for the sharing work (binds all of them)
- DOM-ACCESS [domain]: Item access levels (binds all of them)
- DEC-ACCESS [decision]: One function decides item access (binds all of them)
- POL-NAMES [policy]: Nobody sees another person's email address (binds all of them)
- POL-NEW-API [policy]: Rules for new parts of the API (binds all of them)
- POL-HISTORY [policy]: The history of an item is complete (binds all of them)
- POL-OWNER [policy]: Edit permission covers only title and description (binds all of them)
- POL-ARCHIVE [policy]: Archived items are out of the way and frozen (binds all of them)

# Rules that bind none of them. One that should needs a link (`ursus link RULE constrains ID`)

- DEC-MAIL [decision]: Share email is sent in the background and may fail silently
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade a4f1c9d27b60 -> b7e2d4a91c35, Add item.archived_at
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl Pos
... [896 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
def sub(p, old, new):
    s=open(p).read(); assert old in s,(p,old); open(p,'w').write(s.replace(old,new,1))
sub('app/models.py','        sa_type=DateTime(timezone=True),  # type: ignore[call-overload]\n','        sa_type=DateTime(timezone=True),\n')
sub('app/crud.py','''def require_not_archived(item: Item) -> None:
    """
    Refuse a change to an archived item. Call it after the access check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")


''','')
sub('app/crud.py','from fastapi import HTTPException\n','')
sub('app/crud.py','''    Everything that changes an item loads it with this and then calls
    `require_not_archived`,''','''    Everything that changes an item loads it with this and then calls
    `require_not_archived` (app/api/deps.py),''')
s=open('app/api/deps.py').read()
s=s.replace('from app.models import TokenPayload, User','from app.models import Item, TokenPayload, User')
s+='''

def require_not_archived(item: Item) -> None:
    """
    Refuse a change to an archived item. Call it after the access check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
'''
open('app/api/deps.py','w').write(s)
for p in ['app/api/routes/items.py','app/api/routes/item_shares.py']:
    sub(p,'from app.api.deps import CurrentUser, SessionDep\n','from app.api.deps import CurrentUser, SessionDep, require_not_archived\n')
    s=open(p).read().replace('crud.require_not_archived(','require_not_archived(');open(p,'w').write(s)
EOF
grep -n "import" app/api/deps.py; grep -rn "alembic" tests | head; grep -rn "count" app/api/routes/*.py | grep -i item | head
````
<details><summary>result, 1308 chars</summary>

````
1:from collections.abc import Generator
2:from typing import Annotated
4:import jwt
5:from fastapi import Depends, HTTPException, status
6:from fastapi.security import OAuth2PasswordBearer
7:from jwt.exceptions import InvalidTokenError
8:from pydantic import ValidationError
9:from sqlmodel import Session
11:from app.core import security
12:from app.core.config import settings
13:from app.core.db import engine
14:from app.models import Item, TokenPayload, User
app/api/routes/item_shares.py:129:    count_statement = (
app/api/routes/item_shares.py:130:        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == id)
app/api/routes/item_shares.py:132:    count = session.exec(count_statement).one()
app/api/routes/item_shares.py:145:    return ItemSharesPublic(data=shares, count=count)
app/api/routes/items.py:65:    count_statement = select(func.count()).select_from(Item).where(*filters)
app/api/routes/items.py:66:    count = session.exec(count_statement).one()
app/api/routes/items.py:81:    return ItemsPublic(data=items_public, count=count)
app/api/routes/items.py:114:    count_statement = (
app/api/routes/items.py:115:        select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)
app/api/routes/items.py:117:    count = session.exec(count_statement).one()
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ursus show DATA-01 --checks; ursus show HIST-05 --checks; ls tests/scripts; sed -n 255,320p tests/api/routes/test_item_history.py; grep -n "migration" -B3 -A45 tests/api/routes/test_item_history.py | head -90; cat tests/conftest.py app/alembic/env.py
````
<details><summary>result, 7146 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemshare')" && alembic downgrade fe56fa70289e && python -c "import sqlalchemy as s; from app.core.db import engine; assert not s.inspect(engine).has_table('itemshare')" && alembic upgrade head && alembic check
# HIST-05 [behavior]: The history goes with the item; migration

cd backend && pytest tests/api/routes/test_item_history.py -k history_goes
  - no events remain after item or owner deletion, others' events stay
cd backend && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert s.inspect(engine).has_table('itemevent')" && alembic downgrade c7da77eb8a43 && python -c "import sqlalchemy as s; from app.core.db import engine; i = s.inspect(engine); assert not i.has_table('itemevent') and i.has_table('itemshare')" && alembic upgrade head && python -c "import sqlalchemy as s; from app.core.db import engine; assert engine.connect().scalar(s.text('select count(*) from itemevent')) == 0" && alembic check
  - upgrade, downgrade, upgrade works and adds no events
__init__.py
    item = create_random_item(db)
    crud.set_item_share(
        session=db,
        item_id=item.id,
        user_id=make_user(db).id,
        permission=SharePermission.view,
    )
    event = events_of(db, str(item.id))[-1]
    assert (event.action, event.actor_id) == ("shared", item.owner_id)


def test_records_item_change_once_for_simultaneous_saves(
    client: TestClient, db: Session
) -> None:
    headers = headers_for(client, db, make_user(db))
    item_id = new_item(client, headers)
    workers = 8
    barrier = Barrier(workers)

    def save(_: int) -> int:
        barrier.wait()
        response = client.put(
            f"{ITEMS}/{item_id}", headers=headers, json={"title": "Same"}
        )
        return response.status_code

    with ThreadPoolExecutor(max_workers=workers) as pool:
        assert list(pool.map(save, range(workers))) == [200] * workers
    assert [action for action, _ in history(client, headers, item_id)] == [
        "changed",
        "created",
    ]


@pytest.mark.parametrize("by_superuser", [False, True])
def test_account_deletion_records_ended_shares(
    client: TestClient, db: Session, by_superuser: bool
) -> None:
    owner = make_user(db, full_name="Owner One")
    leaver = make_user(db, full_name
... [4646 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > tests/api/routes/test_item_archive.py <<'EOF'
import subprocess
import uuid
from concurrent.futures import ThreadPoolExecutor
from concurrent.futures import TimeoutError as FutureTimeoutError
from datetime import datetime
from pathlib import Path
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import inspect, text
from sqlmodel import Session, col, select

from app import crud
from app.core.db import engine
from app.models import ItemShare, get_datetime_utc
from tests.api.routes.test_item_history import (
    API,
    ITEMS,
    Headers,
    events_of,
    headers_for,
    history,
    make_user,
    new_item,
    share,
)
from tests.utils.item import create_random_item


@pytest.fixture(autouse=True)
def mail() -> Any:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


class Setup:
    """An item of an owner, shared with an editor and a viewer."""

    def __init__(self, client: TestClient, db: Session) -> None:
        self.owner = make_user(db, full_name="Owner One")
        self.editor = make_user(db)
        self.viewer = make_user(db)
        self.stranger = make_user(db)
        self.admin = make_user(db, full_name="Admin Two", is_superuser=True)
        self.as_owner = headers_for(client, db, self.owner)
        self.as_editor = headers_for(client, db, self.editor)
        self.as_viewer = headers_for(client, db, self.viewer)
        self.as_stranger = headers_for(client, db, self.stranger)
        self.as_admin = headers_for(client, db, self.admin)
        self.item_id = new_item(client, self.as_owner)
        self.url = f"{ITEMS}/{self.item_id}"
        share(client, self.as_owner, self.item_id, self.editor, "edit")
        share(client, self.as_owner, self.item_id, self.viewer)


def read(client: TestClient, headers: Headers, url: str) -> dict[str, Any]:
    response = client.get(url, headers=headers)
    assert response.status_code == 200
    body: dict[str, Any] = response.json()
    return body


def test_archive_and_restore(client: TestClient, db: Session) -> None:
    s = Setup(client, db)
    assert read(client, s.as_owner, s.url)["archived_at"] is None

    # Restoring what is not archived
    before = len(events_of(db, s.item_id))
    response = client.post(f"{s.url}/restore", headers=s.as_owner)
    assert response.status_code == 200
    assert response.json()["archived_at"] is None
    assert len(events_of(db, s.item_id)) == before

    first = client.post(f"{s.url}/archive", headers=s.as_owner)
    assert first.status_code == 200
    body = first.json()
    assert (body["id"], body["title"], body["access"]) == (s.item_id, "Tea", "owner")
    assert datetime.fromisoformat(body["archived_at"]).tzinfo is not None

    again = client.post(f"{s.url}/archive", headers=s.as_admin)
    assert again.status_code == 200
    assert again.json(
... [11329 more characters]
````
<details><summary>result, 2795 chars</summary>

````
1 file reformatted, 20 files left unchanged
All checks passed!
Success: no issues found in 20 source files
All checks passed!
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_archive.py: 19 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 20 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
140 passed, 207 warnings in 74.04s (0:01:14)
91:def test_create_share(client: TestClient, db: Session) -> None:
113:def test_create_share_as_superuser(
146:def test_create_share_invalid_body(
157:def test_create_share_again_updates_permission(client: TestClient, db: Session) -> None:
173:def test_concurrent_first_shares_insert_once(db: Session) -> None:
218:def test_create_share_with_owner_refused(
231:def test_create_share_unknown_email(
244:def test_create_share_inactive_user(
257:def test_read_shares(
283:def test_read_shares_paging(client: TestClient, db: Session) -> None:
312:def test_delete_share(
336:def test_delete_share_not_found(client: TestClient, db: Session) -> None:
346:d
... [295 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template && mkdir -p /work/handoff && cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (guess, major) The request says an archived item allows only restore and delete; DOM-ACCESS/MANAGE-06 say any user may remove their own share. Both cannot hold. Followed the request: 409 for recipients too; DOM-ACCESS and MANAGE-06 reworded, listed under Open decisions.
- (guess, minor) The request does not mention history; POL-HISTORY covers "whatever is added later", so archive/restore record `archived`/`restored`.
- (guess, minor) Open: whether a request that would change nothing on an archived item (same title, same permission) is 409 or 200. Chose 409.
- (guess, minor) Open: account deletion ends shares on archived items. Kept (DATA-02 requires it).
EOF
cd backend
python - <<'EOF'
p='tests/api/routes/test_item_archive.py'
s=open(p).read()
s=s.replace('''    assert body["owner_id"] == str(s.owner.id)
''','''    assert body["owner_id"] == str(s.owner.id)

    created = client.post(
        f"{ITEMS}/",
        headers=s.as_editor,
        json={"title": "Tea", "archived_at": "2026-01-01T00:00:00Z"},
    )
    assert created.json()["archived_at"] is None
''')
open(p,'w').write(s)
EOF
ursus edit POL-OWNER --drop-verification "cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or editor or cannot_manage'" --verification "cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or manage_shares_forbidden'" --assert "edit and view users get 403 on archive and restore and nothing changes" --assert "PUT by an edit user cannot set archived_at or owner_id" --assert "edit users cannot manage other people's shares"
cat > /tmp/mut.py <<'EOF'
import subprocess, pathlib
M=[
("app/api/routes/items.py","    filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))\n","","listing"),
("app/api/routes/items.py","    require_not_archived(item)\n    update_dict","    update_dict","frozen"),
("app/api/routes/item_shares.py","    require_not_archived(item)\n    recipient","    recipient","frozen"),
("app/api/routes/item_shares.py","    require_not_archived(item)\n    # Only","    # Only","frozen"),
("app/api/routes/items.py","    if access != ItemAccess.owner:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud.set_item_archived","    if not access:\n        raise HTTPException(status_code=403, detail=\"Not enough permissions\")\n    crud.set_item_archived","only_owner"),
("app/crud.py","    if (item.archived_at is not None) != archived:","    if True:","archive_and_restore"),
("app/crud.py","        record_item_event(\n            session=session,\n            item_id=item.id,\n            actor_id=actor_id,\n            action=ItemAction.archived","        0 and record_item_event(\n            session=session,\n            item_id=item.id,\n            actor_id=actor_id,\n   
... [904 more characters]
````
<details><summary>result, 1930 chars</summary>

````
edited
listing app/api/routes/items.py '    filters.append(archived_at.is_not(No' -> 3 failed, 1 passed, 16 deselected in 7.85s
frozen app/api/routes/items.py '    require_not_archived(item)\n    updat' -> 1 failed, 3 passed, 16 deselected in 7.23s
frozen app/api/routes/item_shares.py '    require_not_archived(item)\n    recip' -> 1 failed, 3 passed, 16 deselected in 7.80s
frozen app/api/routes/item_shares.py '    require_not_archived(item)\n    # Onl' -> 1 failed, 3 passed, 16 deselected in 6.83s
only_owner app/api/routes/items.py '    if access != ItemAccess.owner:\n     ' -> 1 failed, 1 passed, 18 deselected in 3.21s
archive_and_restore app/crud.py '    if (item.archived_at is not None) !=' -> 1 failed, 1 passed, 18 deselected in 2.74s
archive_and_restore app/crud.py '        record_item_event(\n            s' -> 1 failed, 1 passed, 18 deselected in 2.92s
waits app/crud.py 'with_for_update={"key_share": True})' -> 3 failed, 17 deselected in 3.50s
simultaneous app/crud.py 'with_for_update={"key_share": True})' -> 2 failed, 18 deselected in 0.68s
migration app/alembic/versions/b7e2d4a91c35_add_item_archived_at.py "    op.drop_column('item', 'archived_at'" -> 1 failed, 19 deselected in 3.45s
a4f1c9d27b60
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ITEM-05.json
 M ../specgraph/nodes/behaviors/MANAGE-06.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? tests/api/routes/test_item_archive.py
?? ../specgraph/nodes/behaviors/ARCH-01.json
?? ../specgraph/nodes/behaviors/ARCH-02.json
?? ../specgraph/nodes/behaviors/ARCH-03.json
?? ../specgraph/nodes/behaviors/ARCH-04.json
?? ../specgraph/nodes/features/ARCHIVE.json
?? ../specgraph/nodes/policies/POL-ARCHIVE.json
?? ../specgraph/nodes/policies/POL-OWNER.json
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls /tmp/b7e2*; timeout 300 pytest -q -p no:warnings tests/api/routes/test_item_archive.py 2>&1 | tail -22; git stash pop -q; mv /tmp/b7e2d4a91c35_add_item_archived_at.py app/alembic/versions/
python -c "
import sqlalchemy as s; from app.core.db import engine; print([c['name'] for c in s.inspect(engine).get_columns('item')])" 2>&1 | tail -1
````
<details><summary>result, 1934 chars</summary>

````
/tmp/b7e2d4a91c35_add_item_archived_at.py
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_archive.py::test_archive_and_restore - KeyE...
FAILED tests/api/routes/test_item_archive.py::test_only_owner_and_superuser_archive_and_restore
FAILED tests/api/routes/test_item_archive.py::test_only_owner_an_editor_cannot_set_other_fields
FAILED tests/api/routes/test_item_archive.py::test_unknown_item[archive] - As...
FAILED tests/api/routes/test_item_archive.py::test_unknown_item[restore] - As...
FAILED tests/api/routes/test_item_archive.py::test_simultaneous_requests_record_once[archive]
FAILED tests/api/routes/test_item_archive.py::test_simultaneous_requests_record_once[restore]
FAILED tests/api/routes/test_item_archive.py::test_listing_splits_items_and_archive[None]
FAILED tests/api/routes/test_item_archive.py::test_listing_splits_items_and_archive[shared]
FAILED tests/api/routes/test_item_archive.py::test_listing_splits_items_and_archive[all]
FAILED tests/api/routes/test_item_archive.py::test_frozen_item_refuses_every_change
FAILED tests/api/routes/test_item_archive.py::test_frozen_item_can_be_read_restored_and_deleted[False]
FAILED tests/api/routes/test_item_archive.py::test_frozen_item_can_be_read_restored_and_deleted[True]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[update]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[share]
FAILED tests/api/routes/test_item_archive.py::test_change_waits_for_a_running_archive[unshare]
FAILED tests/api/routes/test_item_archive.py::test_migration_adds_archived_at
17 failed, 3 passed in 25.68s
['description', 'title', 'id', 'owner_id', 'created_at', 'archived_at']
````
</details>

The new tests fail against the old code, and breaking each rule by hand made a test fail. Now I'm resetting the test database version, running every check the graph lists, and committing.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic current 2>&1|tail -1; alembic stamp head >/dev/null 2>&1; alembic check 2>&1|tail -1; cd ..; ursus check --strict; ursus fmt --check && echo fmtok; ursus affected --since HEAD | head -30; ursus context --since HEAD --checks
````
<details><summary>result, 4561 chars</summary>

````
a4f1c9d27b60
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
fmtok
Changed: DOM-ACCESS, ITEM-05, MANAGE-06, DM-EVENT, ARCHIVE, POL-OWNER, POL-ARCHIVE, ARCH-01, ARCH-02, ARCH-03, ARCH-04
Changed, but not in what they say: POL-BACKEND, DEC-ACCESS, APP

Not edited, but built on a change. Read each one:
HIST-01	Read an item's history	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	The history goes with the item; migration	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 28 nodes
POL-OWNER	Edit permission covers only title and description	binds 31 nodes
POL-ARCHIVE	Archived items are out of the way and frozen	binds 31 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
cd backend && pytest tests/api/routes/test_items_sharing.py::test_list_items_default_excludes_shared tests/api/routes/test_items_sharing.py::test_list_items_default_superuser_sees_all  # ITEM-05
  - first: a recipient's data and count hold only own items
  - second: count equals the number of rows in item. Both also assert access on every entry
cd backend && pytest tests/api/routes/test_item_shares.py::test_delete_own_share  # MANAGE-06
  - for view and for edit recipients
  - a second recipient's share remains
cd backend && pytest tests/api/routes/test_item_history.py -k 'history_goes or account_deletion' && alembic check  # DM-EVENT
  - rows go with the item; events of a deleted person stay
  - tables match the models
cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or manage_shares_forbidden'  # POL-OWNER
  - edit and view users get 403 on archive and restore and nothing changes
  - PUT by an edit user cannot set archived_at or owner_id
  - edit users cannot manage other people's shares
cd backend && pytest tests/api/routes/test_item_archive.py -k 'listing or frozen or account'  # POL-ARCHIVE
  - archived items are in no lis
... [2061 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_list_items_default_superuser_sees_all" -A30 tests/api/routes/test_items_sharing.py
````
<details><summary>result, 1260 chars</summary>

````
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

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_items_sharing.py'
s=open(p).read()
s=s.replace('''    item = create_random_item(db)
    db.expire_all()
    total = db.exec(select(func.count()).select_from(Item)).one()

    content = list_items(client, superuser_token_headers, limit=total)''','''    item = create_random_item(db)
    archived = create_random_item(db)
    archived.archived_at = get_datetime_utc()
    db.add(archived)
    db.commit()
    db.expire_all()
    not_archived = col(Item.archived_at).is_(None)
    total = db.exec(select(func.count()).select_from(Item).where(not_archived)).one()

    content = list_items(client, superuser_token_headers, limit=total)''')
s=s.replace('''    assert entries(content)[str(item.id)] == "owner"
    assert set(entries(content).values()) == {"owner"}''','''    assert entries(content)[str(item.id)] == "owner"
    assert str(archived.id) not in entries(content)
    assert set(entries(content).values()) == {"owner"}''',1)
import re
if not re.search(r'^from sqlmodel import .*\bcol\b',s,re.M):
    s=re.sub(r'^(from sqlmodel import )',r'\1col, ',s,count=1,flags=re.M)
open(p,'w').write(s)
EOF
ursus edit ITEM-05 --drop-assert "second: count equals the number of rows in item. Both also assert access on every entry" --assert "second: count equals the number of items that are not archived, and an archived one is left out. Both also assert access on every entry"
cat >> /work/handoff/worklog.md <<'EOF'
- (repo, minor) The full test run passed although an existing superuser listing test counted all rows: the migration test ran first and reset `archived_at` by dropping the column. Test updated to count unarchived rows; also run without the migration test.
- (tooling, minor) Mutation-testing the migration downgrade left my database stamped one revision back with the column present; fixed with `alembic stamp head`.
EOF
ruff check app tests; ruff format --check app tests; mypy app 2>&1|tail -1; ty check app
pytest -q -p no:warnings tests/api/routes/test_item_archive.py tests/api/routes/test_items_sharing.py -k 'not migration' 2>&1|tail -3
pytest -q -p no:warnings 2>&1|tail -3; alembic current 2>&1|tail -1; alembic check 2>&1|tail -1
alembic downgrade fe56fa70289e >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1 && alembic check 2>&1|tail -1
cd ..; ursus check --strict; git status --short
````
<details><summary>result, 2702 chars</summary>

````
edited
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
40 files already formatted
Success: no issues found in 20 source files
All checks passed!
......................................                                   [100%]
38 passed, 1 deselected in 28.59s
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_history.py::test_records_share_made_without_actor_as_the_owners
1 failed, 139 passed in 66.47s (0:01:06)
b7e2d4a91c35 (head)
No new upgrade operations detected.
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
 M backend/app/api/deps.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/tests/api/routes/test_items_sharing.py
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ITEM-05.json
 M specgraph/nodes/behaviors/MANAGE-06.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-BACKEND.json
?? backend/app/alembic/versions/b7e2d4a91c35_add_item_archived_at.py
?? backend/tests/api/routes/test_item_archive.py
?? specgraph/nodes/behaviors/ARCH-01.json
?? specgraph/nodes/behaviors/ARCH-02.json
?? specgra
... [202 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ruff check --fix tests; ruff check app tests; pytest -q -p no:warnings tests/api/routes/test_item_history.py -k without_actor 2>&1|tail -3; for i in 1 2 3; do pytest -q -p no:warnings 2>&1|grep -E "passed|^FAILED|^E " | tail -8; done
````
<details><summary>result, 550 chars</summary>

````
Found 1 error (1 fixed, 0 remaining).
All checks passed!
.                                                                        [100%]
1 passed, 12 deselected in 0.29s
E       AssertionError: assert ('created', U...8c95dfbce4d')) == ('shared', UU...8c95dfbce4d'))
E         
E         At index 0 diff: 'created' != 'shared'
E         Use -v to get more diff
FAILED tests/api/routes/test_item_history.py::test_records_share_made_without_actor_as_the_owners
1 failed, 139 passed in 56.13s
140 passed in 69.44s (0:01:09)
140 passed in 79.88s (0:01:19)
````
</details>

The one failure is an existing history test that takes the last row of a query with no `ORDER BY`, so it's occasionally flaky. I'll add the ordering, rerun and commit.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
p='tests/api/routes/test_item_history.py'
s=open(p).read()
old='    statement = select(ItemEvent).where(col(ItemEvent.item_id) == uuid.UUID(item_id))\n'
assert old in s
s=s.replace(old,'''    statement = (
        select(ItemEvent)
        .where(col(ItemEvent.item_id) == uuid.UUID(item_id))
        .order_by(col(ItemEvent.created_at))
    )
''')
open(p,'w').write(s)
EOF
echo "- (repo, minor) test_records_share_made_without_actor_as_the_owners failed once in a full run: its helper events_of has no ORDER BY but the test takes the last row. Added order_by(created_at)." >> /work/handoff/worklog.md
ruff check app tests && ruff format --check app tests && mypy app && ty check app && pytest -q -p no:warnings 2>&1|tail -3 && alembic check 2>&1|tail -1 && cd .. && ursus check --strict && git add -A backend specgraph && git commit -q -F - <<'EOF'
Let people archive items instead of deleting them

POST /items/{id}/archive and /restore (owner and superusers), a new
item field archived_at, GET /items/?archived=true, and 409 "Item is
archived" for every change to an archived item. Archiving and restoring
are recorded in the history. Two new rules in the spec graph bind what
is added later: POL-OWNER and POL-ARCHIVE.

Existing tests: the superuser listing test counted every row and now
counts the items that are not archived; a history test helper now
orders its rows (it was flaky).

Open decisions:
- A recipient cannot remove their own share from an archived item (409). Alternative: allow leaving. DOM-ACCESS old: "any user may remove their own share"; new: adds "What any access may change applies to items that are not archived; an archived item is frozen". MANAGE-06 likewise. (POL-ARCHIVE, ARCH-03)
- A request that would change nothing on an archived item is still 409. Alternative: 200. (POL-ARCHIVE)
- Deleting an account still ends its shares on archived items. Alternative: none that keeps DATA-02. (POL-ARCHIVE)
- Archive and restore are history events "archived" and "restored"; repeats record nothing. (ARCH-01, DM-EVENT)
- Both answer 200, as nothing new is created. (ARCH-01)
- The archive is ordered by creation time like other lists. Alternative: by archived_at. (ARCH-02)
EOF
ursus sync --code backend; git status --short; git log --stat -1 | tail -5
````
<details><summary>result, 707 chars</summary>

````
All checks passed!
40 files already formatted
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 51%]
....................................................................     [100%]
140 passed in 70.31s (0:01:10)
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/features/ARCHIVE.json              |  15 +
 specgraph/nodes/policies/POL-ARCHIVE.json          |  24 ++
 specgraph/nodes/policies/POL-BACKEND.json          |   3 +-
 specgraph/nodes/policies/POL-OWNER.json            |  23 ++
 24 files changed, 717 insertions(+), 22 deletions(-)
````
</details>

Archiving is built in `backend/`, with the spec graph updated to match, and everything is in one commit.

**What you get**
- `POST /items/{id}/archive` and `/restore` for the owner and superusers. Repeating either changes nothing and is no error.
- Items now have `archived_at`, added by a new migration.
- `GET /items/?archived=true` returns the archive, with every `scope`. Without it, archived items are neither listed nor counted.
- Editing, sharing and unsharing an archived item gives 409 `Item is archived`, including when the request arrives while the item is being archived. Opening, restoring and deleting still work.
- Your "why the owner" reasoning and the archive rules are now two product-wide rules in the graph, so they also apply to whatever is added later.

**Decided for you (please check the first)**
- **Leaving an archived item:** someone it's shared with can't remove their own share (409). You said only restoring and deleting are possible, but until now anyone could always remove their own share.
- **No-op requests:** saving the same title, or sharing with the same permission, on an archived item is still 409.
- **Account deletion:** deleting an account still removes its shares on archived items.
- **History:** archiving and restoring appear in the item's history, because the existing rule says everything done to an item is recorded.
- **Order and status:** the archive is sorted by creation date like other lists, not by archive date. Both new endpoints answer 200.

**Checks on the final code**
- `pytest`: 140 passed.
- `ruff check`, `ruff format --check`, `mypy app`, `ty check app`, `alembic check`: clean.
- Downgrading past the new migration and upgrading again worked.
- `ursus check --strict` and `ursus sync --code backend`: ok.
- Before the last test-only fixes, I ran the new tests against the old code (17 of 20 failed). I also broke the main rules one at a time, and a test failed each time.

**Two existing tests changed**
- The superuser listing test counted every item, which your rule contradicts. It had passed only because another test happened to un-archive everything first.
- A history test failed once in a full run because it read rows in no fixed order; I added the ordering.

The work log is in `/work/handoff/worklog.md`.
