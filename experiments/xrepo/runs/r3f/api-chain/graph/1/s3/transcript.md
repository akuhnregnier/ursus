# 1 / s3


**1. Bash** 
````
cd /work/full-stack-fastapi-template; ls -a; cat CLAUDE.md AGENTS.md 2>/dev/null; ls specgraph specgraph/nodes .claude/skills /work/handoff; git log --oneline | head; git status --short
````
<details><summary>result, 804 chars</summary>

````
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
453427a Let people archive items instead of deleting them
23686ee Add item history and stop showing other people's email addresses
ad85475 Initial commit
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ursus --help
````
<details><summary>result, 17973 chars</summary>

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
2. **Context, before the first line of code.** `ursus context ID...` with all nodes of the task that were there before, in one call. It prints what they say and everything that binds them, also indirectly: rules from their groups and layers, the contracts they implement and the rules on those, what they build on with its contracts. That is all you need, and it is already short:
    - **You wrote or changed nodes in step 1?** Then also `ursus context --since HEAD --titles`, before any code. It repeats no text; it shows which rules bind the new nodes and which bind none of them. For each rule: does it bind every node it should (if not, link it), and does the node's text keep to it?
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is syntax. Do not cut the output (`head`, `grep`): every rule in it is binding. If it is too long to be shown at once, split the nodes over two calls or read it from a file to the end.
    - You have just read the rules in full in the outline? `--rule-titles` names them only, and the contracts stay in full. `ursus show ID` for a rule whose text you have not seen.
    - "Named or linked above but not included": read those that the work touches (`ursus show ID...`). "Other work" is not yours: leave it out.
    - The graph does not say what the code already has: where a dependency may be missing, `--basis` prints it in full, and building it is part of the task.
3. **Implement** only what the nodes say. Re-read reuse and 
... [15473 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/workflow.md /opt/ursus/docs/constraints.md
````
<details><summary>result, 25280 chars</summary>

````
# Nodes

APP [feature]: Items app: what people do with their items
  ARCHIVE [feature]: Archive items
    ARCH-01 [behavior]: Archive and restore an item
    ARCH-02 [behavior]: Listing the archive
    ARCH-03 [behavior]: An archived item refuses changes
    ARCH-04 [behavior]: Migration adds archived_at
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

Nobody is shown somebody else's email address, in any API response, mail or whatever i
... [22780 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls . app app/api app/api/routes app/alembic/versions tests tests/api/routes tests/utils app/email-templates app/email-templates/*; cat app/models.py app/crud.py app/utils.py app/api/routes/item_shares.py app/api/routes/users.py app/api/main.py app/api/deps.py
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/bd580a11-1c06-411b-b7c4-1b9f96148a42/tool-results/bolrtepoo.txt

Preview (start and end):
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html

.:
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

app:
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

app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
a4f1c9d27b60_add_itemevent_table.py
[… 33.7KB omitted …]
    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
)


def get_db() -> Generator[Session]:
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(reusable_oauth2)]


def get_current_user(session: SessionDep, token: TokenDep) -> User:
    try:
        payload = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        token_data = TokenPayload(**payload)
    except InvalidTokenError, ValidationError:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Could not validate credentials",
        )
    user = session.get(User, token_data.sub)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


def get_current_active_superuser(current_user: CurrentUser) -> User:
    if not current_user.is_superuser:
        raise HTTPException(
            status_code=403, detail="The user doesn't have enough privileges"
        )
    return current_user


def require_not_archived(item: Item) -> None:
    """
    Refuse a change to an archived item. Call it after the access check.
    """
    if item.archived_at is not None:
        raise HTTPException(status_code=409, detail="Item is archived")
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context MAIL-01 MAIL-02 NAMES-01 DATA-02 HIST-05 ARCH-03 ARCH-04 NAMES-02 HIST-04; ursus show DM-SHARE MANAGE-04 --checks
````
<details><summary>result, 16331 chars</summary>

````
# MAIL-01 [behavior]: First share emails the recipient

When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
- `Who shared it` is the caller (also when a superuser shares another's item), named by their display name, never with an address.
- Decision: sharing again after the share was removed is a first share and emails again.
- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
- Template source packages/react-email/emails/item_shared.tsx (modelled on new_account.tsx, placeholders project_name, item_title, shared_by, link), exported to backend/app/email-templates/item_shared.html with `bun run email:export` (run `bun install` first). Keep only the new html file; revert changes export makes to other templates. If bun cannot install packages, write the html by hand after new_account.html and say so in the commit message.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-02, NAMES-01

# MAIL-02 [behavior]: A mail problem never fails sharing

When rendering or sending the share email raises, or email is not configured, POST /items/{id}/shares still returns 200 and the share is stored.

Rules: the shared ones, DOM-ACCESS, DEC-MAIL
In: SHARE-MAIL
Depends on: MANAGE-01

# NAMES-01 [behavior]: A person's display name

Others see a person as their full name; if there is none (missing or only whitespace), the part of their email address before the @; and Former member when the account is deactivated or deleted.

Rules: the shared ones
In: NAMES

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: the shared ones, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE
... [13831 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls -R app/api app/alembic/versions tests; cat app/models.py
````
<details><summary>result, 6942 chars</summary>

````
app/alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
a4f1c9d27b60_add_itemevent_table.py
b7e2d4a91c35_add_item_archived_at.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py

app/api:
__init__.py
deps.py
main.py
routes

app/api/routes:
__init__.py
item_shares.py
items.py
login.py
private.py
users.py
utils.py

tests:
__init__.py
api
conftest.py
crud
scripts
utils

tests/api:
__init__.py
routes

tests/api/routes:
__init__.py
test_item_archive.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_names.py
test_private.py
test_users.py

tests/crud:
__init__.py
test_user.py

tests/scripts:
__init__.py

tests/utils:
__init__.py
item.py
user.py
utils.py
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
    id: uuid.UUID = F
... [4442 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/utils.py
````
<details><summary>result, 13778 chars</summary>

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
    ItemEvent,
    ItemShare,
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
    How a person is named to others; None stands for a deleted account.
    """
    if user is None or not user.is_active:
        return "Former member"
    return (user.full_name or "").strip() or user.email.partition("@")[0]


def to_user_public(
    user: User, *, viewer_id: uuid.UUID | None = None, sent_email: str | None = None
) -> UserPublic:
    """
    The user as the caller may see them.

    The address is included only for the user themselves (`viewer_id`), or when
    the caller sent exactly that address in this request (`sent_email`).
    """
    sees_email = user.id == viewer_id or user.email == sent_email
    return UserPublic.model_validate(
        user,
        update={
            "email": user.email if sees_email else None,
            "name": display_name(user),
        },
    )


def delete_user(*, session: Session, user: User, actor_id: uuid.UUID) -> None:
    """
    Delete an account with its items, recording the shares that end with it.
    """
    # B
... [11278 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/main.py app/api/deps.py
````
<details><summary>result, 15428 chars</summary>

````
import logging
import uuid
from typing import Any

from fastapi import APIRouter, BackgroundTasks, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, require_not_archived
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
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
    session: SessionDep,
    current_user: User,
    id: uuid.UUID,
    *,
    for_change: bool = False,
) -> tuple[Item, ItemAccess | None]:
    item = (
        crud.get_item_for_change(session=session, item_id=id)
        if for_change
        else session.get(Item, id)
    )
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
    require_not_archived(item)
    recipient = crud.get_user_by_email(session=session, email=share_in.email)
    if not recipient or not recipient.is_active:
        raise HTTPException(status_code=404, detail="User not found")
    if recipient.id == item.owner_id:
        raise HTTPExcepti
... [12928 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/items.py app/api/routes/login.py app/api/routes/utils.py app/api/routes/private.py; cat tests/conftest.py tests/utils/*.py
````
<details><summary>result, 17434 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep, require_not_archived
from app.models import (
    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
    ItemEventPublic,
    ItemEventsPublic,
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
    archived: bool = False,
) -> Any:
    """
    Retrieve items.

    Without `scope`: own items (superusers: all items). `shared`: items shared
    with you. `all`: own items and items shared with you. Archived items are
    left out; `archived=true` returns them instead of the others.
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
    archived_at = col(Item.archived_at)
    filters.append(archived_at.is_not(None) if archived else archived_at.is_(None))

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
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", respo
... [14934 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/app/email-templates/item_shared.html; cat packages/react-email/emails/item_shared.tsx; ls packages/react-email packages/react-email/*; cat packages/react-email/package.json package.json; which bun node; ls node_modules packages/react-email/node_modules | head; cat .pre-commit-config.yaml backend/scripts/lint.sh
````
<details><summary>result, 11981 chars</summary>

````
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody style="width:100%"><tr style="width:100%"><td data-id="__react-email-column" style="padding:40px 36px 32px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><hr style="width:32px;border:0;border-top:3px solid #00897b;margin:0 0 16px"/><p style="font-size:13px;line-height:20px;color:#334155;font-weight:700;letter-spacing:1px;margin:0 0 32px;text-transform:uppercase;margin-top:0
... [9481 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; git status --short; timeout 90 bun install --frozen-lockfile 2>&1 | tail -8; git status --short; cd backend; ursus show HIST-01 DOM-ACCESS --checks; ursus show HIST-01; ursus show POL-OWNER POL-ARCHIVE DEC-MAIL POL-NEW-API DM-EVENT MAIL-01 --checks; cat ../packages/react-email/ui/Layout.tsx; cat app/alembic/versions/b7e2d4a91c35_add_item_archived_at.py
````
<details><summary>result, 5945 chars</summary>

````
[4.04ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [10.60s]
# HIST-01 [behavior]: Read an item's history

cd backend && pytest tests/api/routes/test_item_history.py -k read_history
  - newest first, data/count shape, only this item's events
  - skip and limit page, count is the total
  - limit 101 and negative values are 422, 100 is accepted
  - owner, edit, view and superuser read it; stranger 403; unknown item 404
  - by follows NAMES-01, never an address
  - the history list has at most 100 entries

# DOM-ACCESS [domain]: Item access levels

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)
# HIST-01 [behavior]: Read an item's history

GET /items/{id}/history answers {data, count} with one {action, by, at} per event of that item, newest first, with skip (default 0) and limit (default 100, at most 100); count is the number of all events of the item. by is the person's display name at the time of reading. Everybody who can open the item (owner, superuser, edit, view) can read it; errors follow DOM-ACCESS. Negative skip or limit is refused with 422.
--- links out:
depends_on	DM-EVENT	ItemEvent table
depends_on	NAMES-01	A person's display name
--- linked from:
contains	HISTORY	What happened to an item
# POL-OWNER [policy]: Edit permission covers only title and description

cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or manage_shares_forbidden'
  - edit and view users get 403 on archive and restore and nothing changes
  - PUT by an edit user cannot set archived_at or owner_id
  - edit users cannot manage other people's shares

# POL-ARCHIVE [policy]: Archived items are out of the way and frozen

cd backend && pytest tests/api/routes/test_item_archive.py -k 'listing or frozen or account'
  - archived items are in no list and no count, except the archive
  - every change to an archived item is 409, superusers included
  - reading by address and deleting still work
  - account deletion still ends shares on archived items

# DEC-MAIL [decision]: Share email is sent in the background and may fail silently

(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)

# POL-NEW-API [policy]: Rules for new parts of the API

cd backend && pytest tests/api/routes/test_item_history.py -k read_history
  - the history list refuses limit 101 with 422

# DM-EVENT [data_model]: ItemEvent table


... [3445 more characters]
````
</details>

I've read the graph and the code, and I'm now writing the comments spec into the graph before any code.


**12. Bash** 
````
cd /work/full-stack-fastapi-template
cat >> /work/full-stack-fastapi-template/.git/info/exclude </dev/null
T=tests/api/routes/test_item_comments.py
N=tests/api/routes/test_notifications.py
set -e
ursus new feature COMMENTS --parent APP --title "Discuss an item" --text "People an item belongs to or is shared with talk about it at the item. Backend only (backend/); all paths are below /api/v1."
ursus new feature MAIL-SETTINGS --parent APP --title "Which mail people get" --text "What we send to people and how they switch it off."
ursus new policy POL-COMMENT-PRIVACY --severity hard --title "Superusers learn nothing about other people's comments" \
 --text "A superuser learns nothing about the comments on an item, neither what they say nor that there are any, unless the item belongs to them or is shared with them. Superuser rights give no access to anything that comes from comments, in the API, in mail or in whatever is added later; where a superuser asks for comments of such an item the answer is 403. This is promised in the privacy statement." \
 --link constrains:APP --verification "cd backend && pytest $T -k 'superuser'" --assert "a superuser who is not a member gets 403 on list, add and remove, archived or not" --assert "their view of the history has no comment events, in data or count" --assert "they get no comment mail"
ursus new policy POL-MAIL --severity hard --title "Mail that people can switch off, and never about their own action" \
 --text "Every mail that is not about the account itself (new account, forgotten password), whatever the occasion and whatever is added later: is not sent to somebody who has switched email_notifications off, and ends with the sentence 'You can switch these mails off in your settings.' Nobody gets a mail about something they did themselves. Mail about the account is sent whatever the setting." \
 --link constrains:APP --verification "cd backend && pytest $N" --assert "switched off: no share, comment or test mail" --assert "new account and password recovery mail are still sent" --assert "share, comment and test mail end with the sentence; account mail does not have it" --assert "no mail about one's own share or comment"

ursus new data_model DM-COMMENT --parent COMMENTS --title "ItemComment table" \
 --text "Table itemcomment: one row per comment: id, item_id (rows go when the item goes, by database cascade), author_id (kept as an empty reference when that account is deleted), text (at most 2000 characters) and the time. No ORM relationships. A new Alembic revision after b7e2d4a91c35 only creates and drops this table." \
 --verification "cd backend && pytest $T -k 'account_deletion or goes_with' && alembic check" --assert "rows go with the item; comments of a deleted person stay" --assert "tables match the models"

ursus new behavior CMT-01 --parent COMMENTS --title "List an item's comments" \
 --text "GET /items/{id}/comments answers {data, count} with one {id, text, author_name, created_at, mine} per comment 
... [7294 more characters]
````
<details><summary>result, 525 chars</summary>

````
created nodes/features/COMMENTS.json
created nodes/features/MAIL-SETTINGS.json
created nodes/policies/POL-COMMENT-PRIVACY.json
created nodes/policies/POL-MAIL.json
created nodes/data-models/DM-COMMENT.json
created nodes/behaviors/CMT-01.json
created nodes/behaviors/CMT-02.json
created nodes/behaviors/CMT-03.json
created nodes/behaviors/CMT-04.json
created nodes/behaviors/HIST-06.json
created nodes/behaviors/CMT-05.json
created nodes/behaviors/PREF-01.json
created nodes/behaviors/PREF-02.json
ok: 0 error(s), 0 warning(s)
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
ursus edit POL-OWNER --replace "is up to the owner and superusers. This holds for whatever else is added to items. The one exception: anyone may remove their own share (DOM-ACCESS)." "is up to the owner and superusers. This holds for whatever else is added to items. The exceptions: anyone may remove their own share (DOM-ACCESS); and comments, which are talk about the item and not part of it: the owner and everybody it is shared with, view included, may add them and remove their own, the owner removes any, and superuser rights count for nothing there (POL-COMMENT-PRIVACY)."
ursus edit DOM-ACCESS --replace "view may only read." "view may only read, apart from commenting (below)." --replace "Error order on" "Comments are the exception to all of this (POL-COMMENT-PRIVACY): for them only the item's owner and the people it is shared with count, a superuser being no more than what their ownership or share makes them; all of these may read, add and remove their own comments, and the owner removes any. Error order on"
ursus edit DEC-ACCESS --replace "instead of comparing owner_id inline." "instead of comparing owner_id inline. What a person is to an item without superuser rights (comments, comment mail, comment history) comes from \`get_item_membership(*, session, user, item)\` next to it, on which get_item_access builds."
ursus edit DEC-MAIL --title "Notification mail is sent in the background and may fail silently" --replace "After the share is committed, the POST route schedules the mail" "After the share or comment is committed, the POST route schedules the mail" --replace "The route module imports send_email from app.utils by name, so tests patch \`app.api.routes.item_shares.send_email\`. Tests of sharing must patch send_email" "Each route module imports send_email from app.utils by name, so tests patch \`app.api.routes.item_shares.send_email\` or \`app.api.routes.item_comments.send_email\`. Tests of sharing and commenting must patch send_email"
ursus link DEC-MAIL constrains CMT-04
ursus edit DM-EVENT --replace "archived, restored)" "archived, restored, comment_added, comment_removed)"
ursus edit HIST-01 --replace "count is the number of all events of the item." "count is the number of all events of the item that the caller may see (HIST-06 withholds comment events from superusers who are neither owner nor shared)."
ursus link HIST-01 depends_on HIST-06 || true
ursus edit ARCH-03 --replace "and DELETE /items/{id}/shares/{user_id} (a recipient removing their own share included)" ", DELETE /items/{id}/shares/{user_id} (a recipient removing their own share included), POST /items/{id}/comments and DELETE /items/{id}/comments/{comment_id}" --replace "GET of the item, its history and its shares" "GET of the item, its history, its shares and its comments"
ursus edit MAIL-01 --replace "changing or repeating an existing share sends nothing." "changing or repeating an existing share sends nothing, and neither does s
... [162 more characters]
````
<details><summary>result, 4720 chars</summary>

````
edited
edited
edited
edited
linked
edited
edited
linked
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, HIST-01, DM-EVENT, POL-OWNER, ARCH-03, COMMENTS, MAIL-SETTINGS, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, HIST-06, CMT-05, PREF-01, PREF-02
Changed, but not in what they say: APP, HISTORY

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	The history goes with the item; migration	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 31 nodes
DEC-ACCESS	One function decides item access	binds 24 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-OWNER	Edit permission covers only title and description	binds 34 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 34 nodes
POL-MAIL	Mail that people can switch off, and never about their own action	binds 34 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

DOM-ACCESS [domain]: Item access levels (constrains ARCHIVE, constrains HISTORY, constrains SHARE)
DEC-ACCESS [decision]: One function decides item access (constrains ARCHIVE, constrains HISTORY, constrains SHARE-ITEMS, constrains SHARE-MANAGE)
DEC-MAIL [decision]: Notification mail is sent in the background and may fail silently (constrains CMT-04, constrains SHARE-MAIL)
MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02, depends_on NAMES-01)
HIST-01 [behavior]: Read an item's history (in HISTORY, depends_on DM-EVENT, depends_on HIST-06, depends_on NAMES-01)
DM-EVENT [data_model]: ItemEvent table (in HISTORY)
POL-OWNER [policy]: Edit permission covers only title and description (constrains APP)
ARCH-03 [behavior]: An archived item refuses changes (in ARCHIVE, depends_on ARCH-01, depends_on MANAGE-01, depends_on MANAGE-05)
COMMENTS [feature]: Discuss an item (in A
... [2220 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template
ursus link DOM-ACCESS constrains COMMENTS && ursus link DEC-ACCESS constrains COMMENTS && ursus link DEC-ACCESS constrains CMT-04 2>/dev/null; ursus link POL-BACKEND constrains COMMENTS && ursus link POL-BACKEND constrains MAIL-SETTINGS; ursus check --strict; mkdir -p /work/handoff; printf '# Work log\n\n' > /work/handoff/worklog.md
````
<details><summary>result, 63 chars</summary>

````
linked
linked
linked
linked
linked
ok: 0 error(s), 0 warning(s)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template
ursus unlink DEC-ACCESS constrains CMT-04
ursus edit DM-COMMENT --replace "A new Alembic revision after b7e2d4a91c35 only creates and drops this table." "Its own Alembic revision, after b7e2d4a91c35, only creates and drops this table."
ursus edit CMT-05 --drop-verification "cd backend && pytest tests/api/routes/test_item_comments.py -k 'account_deletion or goes_with' && alembic downgrade -1 && alembic upgrade head && alembic check" --verification "cd backend && pytest tests/api/routes/test_item_comments.py -k 'account_deletion or goes_with' && alembic downgrade b7e2d4a91c35 && alembic upgrade head && alembic check" --assert "comments go with the item and with the owner's account" --assert "comments of a deleted person stay as Former member" --assert "the migration is reversible"
cd backend
python - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)>=1,(p,old); open(p,'w').write(s.replace(old,new,count))
m='app/models.py'
sub(m,"from pydantic import EmailStr\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String","from pydantic import EmailStr, field_validator\nfrom sqlalchemy import true\nfrom sqlmodel import DateTime, Field, Relationship, SQLModel, String")
sub(m,'''    email: EmailStr | None = Field(default=None, max_length=255)


class UpdatePassword''','''    email: EmailStr | None = Field(default=None, max_length=255)
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Leaving it out keeps the setting (defaults are not validated)
        if value is None:
            raise ValueError("email_notifications cannot be null")
        return value


class UpdatePassword''')
sub(m,'''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items:''','''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items:''')
sub(m,'''class UsersPublic(SQLModel):''','''# What people get about their own account: their settings included
class UserMePublic(UserPublic):
    email_notifications: bool


class UsersPublic(SQLModel):''')
sub(m,'''    restored = "restored"
''','''    restored = "restored"
    comment_added = "comment_added"
    comment_removed = "comment_removed"
''')
sub(m,'''# Properties to return via API, id is always required
class ItemPublic''','''# Database model, no ORM relationships: rows are removed by database cascades
class ItemComment(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the author's account is deleted
    author_id: uuid.UUID | None = Field(
        foreign_key="user.id", i
... [17686 more characters]
````
<details><summary>result, 3979 chars</summary>

````
unlinked
edited
edited
emails export: rendering item_shared.cjs
emails export: rendering new_account.cjs
emails export: rendering reset_password.cjs
emails export: rendering test_email.cjs
emails export: ✔ Rendered all files
emails export: Copying static files
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_commented.html
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
emails lint: Checked 13 files in 11ms. No fixes applied.
emails lint: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/api/routes/utils.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/email-templates/test_email.html
 M backend/app/models.py
 M backend/app/utils.py
 M packages/react-email/emails/item_shared.tsx
 M packages/react-email/emails/test_email.tsx
 M packages/react-email/ui/Layout.tsx
 M specgraph/graph.json
 M specgraph/nodes/behaviors/ARCH-03.json
 M specgraph/nodes/behaviors/HIST-01.json
 M specgraph/nodes/behaviors/MAIL-01.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-ACCESS.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ACCESS.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/features/HISTORY.json
 M specgraph/nodes/policies/POL-BACKEND.json
 M specgraph/nodes/policies/POL-OWNER.json
?? backend/app/alembic/versions/c5a8e3f16d42_add_itemcomment_table.py
?? backend/app/alembic/versions/d9b4f7a20c63_add_user_email_notifications.py
?? backend/app/api/routes/item_comments.py
?? backend/app/email-templates/item_commented.html
?? packages/react-email/emails/item_commented.tsx
?? specgraph/nodes/behaviors/CMT-01.json
?? specgraph/nodes/behaviors/CMT-02.json
?? specgraph/nodes/behaviors/CMT-03.json
?? specgraph/nodes/behaviors/CMT-04.json
?? specgraph/nodes/behaviors/CMT-05.json
?? specgraph/nodes/behaviors/HIST-06.json
?? specgraph/nodes/behaviors/PREF-01.json
?? specgraph/nodes/behaviors/PREF-02.json
?? specgraph/nodes/data-models/DM-COMMENT.json
?? specgraph/nodes/features/COMMENTS.json
?? specgraph/nodes/features/MAIL-SETTINGS.json
?? specgraph/nodes/policies/POL-COMMENT-PRIVACY.json
?? specgraph/nodes/policies/POL-M
... [1479 more characters]
````
</details>

Code and templates are in place. Next, the tests.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 1,140p tests/api/routes/test_item_history.py; grep -n "def test_share_email" -A30 tests/api/routes/test_item_shares.py | head -50; grep -n "password_recovery\|def test_create_user_new_email\|send_email" -B3 -A6 tests/api/routes/test_login.py tests/api/routes/test_users.py | head -60
````
<details><summary>result, 7719 chars</summary>

````
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from threading import Barrier
from typing import Any
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import Item, ItemAction, ItemEvent, SharePermission, User, UserCreate
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"

Headers = dict[str, str]


@pytest.fixture(autouse=True)
def no_emails() -> Any:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name or random_lower_string(),
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> Headers:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def new_item(client: TestClient, headers: Headers) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: Headers,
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


def history(client: TestClient, headers: Headers, item_id: str) -> list[list[str]]:
    response = client.get(f"{ITEMS}/{item_id}/history", headers=headers)
    assert response.status_code == 200
    return [[event["action"], event["by"]] for event in response.json()["data"]]


def events_of(db: Session, item_id: str) -> list[ItemEvent]:
    db.expire_all()
    statement = (
        select(ItemEvent)
        .where(col(ItemEvent.item_id) == uuid.UUID(item_id))
        .order_by(col(ItemEvent.created_at))
    )
    return list(db.exec(statement).all())


def test_read_history_shape_order_and_paging(client: TestClient,
... [5219 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/utils/comments.py <<'EOF'
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"
OPT_OUT_SENTENCE = "You can switch these mails off in your settings."

Headers = dict[str, str]


def make_user(
    db: Session, *, full_name: str | None = None, is_superuser: bool = False
) -> User:
    user_in = UserCreate(
        email=random_email(),
        password=random_lower_string(),
        full_name=full_name or random_lower_string(),
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> Headers:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def new_item(client: TestClient, headers: Headers, title: str = "Tea") -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": title})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: Headers,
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


def comment(
    client: TestClient, headers: Headers, item_id: str, text: str = "Hello"
) -> str:
    response = client.post(
        f"{ITEMS}/{item_id}/comments", headers=headers, json={"text": text}
    )
    assert response.status_code == 201, response.text
    return str(response.json()["id"])
EOF
cat > tests/api/routes/test_item_comments.py <<'EOF'
import uuid
from dataclasses import dataclass
from datetime import datetime
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.models import ItemComment, ItemEvent, User
from tests.utils.comments import (
    API,
    ITEMS,
    Headers,
    comment,
    headers_for,
    make_user,
    new_item,
    share,
)


@pytest.fixture(autouse=True)
def share_mail() -> Any:
    with patch("app.api.routes.item_shares.send_email") as mock:
        yield mock


@pytest.fixture(autouse=True)
def send_email() -> Any:
    with (
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
        patch("app.api.routes.item_comments.send_email") as mock,
    ):
        yield mock


@dataclass
class Case:
    """An item with its owner, a viewer, an editor and a str
... [22701 more characters]
````
<details><summary>result, 3504 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade b7e2d4a91c35 -> c5a8e3f16d42, Add itemcomment table
INFO  [alembic.runtime.migration] Running upgrade c5a8e3f16d42 -> d9b4f7a20c63, Add user.email_notifications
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
tests/api/routes/test_item_comments.py: 17 warnings
tests/api/routes/test_item_history.py: 12 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_notifications.py: 7 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 20 warnings
tests/api/routes/test_item_comments.py: 21 warnings
tests/api/routes/test_item_
... [1004 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/(event.action.value, event.actor_id)/(str(event.action), event.actor_id)/' tests/api/routes/test_item_comments.py; pytest -q -p no:warnings tests/api/routes/test_item_comments.py 2>&1 | grep -E "Error|assert|passed|failed|^E" | head -30
````
<details><summary>result, 739 chars</summary>

````
        assert body["count"] == 1
        assert body["data"][0]["text"] == "stays"
        assert body["data"][0]["author_name"] == "Former member"
        assert body["data"][0]["mine"] is False
>       assert crud.get_user_by_email(session=db, email=case.viewer.email) is None
        # assert mapper is _state_mapper(state)
            raise orm_exc.DetachedInstanceError(
                raise sa_exc.InvalidRequestError(
>           raise orm_exc.ObjectDeletedError(state)
E           sqlalchemy.orm.exc.ObjectDeletedError: Instance '<User at 0x7fee51143750>' has been deleted, or its row is otherwise not present.
../.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py:1686: ObjectDeletedError
1 failed, 16 passed in 12.73s
````
</details>

That last failure is a mistake in my test: it reads an object for a row that has been deleted. I'll drop the line, then run the suite and the checks.


**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i '/assert crud.get_user_by_email(session=db, email=case.viewer.email) is None/d; s/^from app import crud\n//' tests/api/routes/test_item_comments.py; sed -i '/^from app import crud$/d' tests/api/routes/test_item_comments.py
ruff format app tests >/dev/null; ruff check app tests; ruff format app tests --check; mypy app; ty check app; pytest -q -p no:warnings 2>&1 | tail -3; git status --short
````
<details><summary>result, 3225 chars</summary>

````
ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:137:25
    |
136 | def test_add_comment_and_remove_comment_on_archived_item(
137 |     client: TestClient, db: Session, case: Case
    |                         ^^
138 | ) -> None:
139 |     comment_id = comment(client, case.as_viewer, case.item_id, "before")
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:336:25
    |
335 | def test_comment_mail_recipients(
336 |     client: TestClient, db: Session, case: Case, send_email: MagicMock
    |                         ^^
337 | ) -> None:
338 |     # Nobody else commented yet: the owner only, and not for their own comment
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:446:25
    |
445 | def test_comments_after_account_deletion(
446 |     client: TestClient, db: Session, case: Case
    |                         ^^
447 | ) -> None:
448 |     comment(client, case.as_viewer, case.item_id, "stays")
    |

Found 3 errors.
44 files already formatted
Success: no issues found in 21 source files
All checks passed!
........................................................................ [ 87%]
....................                                                     [100%]
164 passed in 85.25s (0:01:25)
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/api/routes/utils.py
 M app/crud.py
 M app/email-templates/item_shared.html
 M app/email-templates/test_email.html
 M app/models.py
 M app/utils.py
 M ../packages/react-email/emails/item_shared.tsx
 M ../packages/react-email/emails/test_email.tsx
 M ../packages/react-email/ui/Layout.tsx
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/ARCH-03.json
 M ../specgraph/nodes/behaviors/HIST-01.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ACCESS.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/features/HISTORY.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
 M ../specgraph/nodes/policies/POL-OWNER.json
?? app/alembic/versions/c5a8e3f16d42_add_itemcomment_table.py
?? app/alembic/versions/d9b4f7a20c63_add_user_email_notifications.py
?? app/api/routes/item_comments.py
?? app/email-templates/item_commented.html
?? tests/api/routes/test_item_comments.
... [725 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
p='tests/api/routes/test_item_comments.py'
s=open(p).read()
for n in ['test_add_comment_and_remove_comment_on_archived_item','test_comment_mail_recipients','test_comments_after_account_deletion']:
    i=s.index(f'def {n}(')
    j=s.index(') -> None:',i)
    s=s[:i]+s[i:j].replace(' db: Session,','')+s[j:]
s=s.replace('def test_add_comment_and_remove_comment_on_archived_item','def test_add_comment_and_remove_comment_on_archived_item')
open(p,'w').write(s)
EOF
ruff format app tests; ruff check app tests
cat > /tmp/mut.py <<'EOF'
import subprocess
R='app/api/routes/'
M=[
 ('superuser member',R+'item_comments.py','crud.get_item_membership(\n        session=session, user=current_user, item=item\n    )','crud.get_item_access(\n        session=session, user=current_user, item=item\n    )'),
 ('no member check',R+'item_comments.py','if not membership:','if False:'),
 ('list other items',R+'item_comments.py','        .where(ItemComment.item_id == id)\n        .order_by','        .order_by'),
 ('count other items',R+'item_comments.py','select(ItemComment).where','select(ItemComment).where') ,
 ('count all',R+'item_comments.py','select(ItemComment).where(ItemComment.item_id == id)','select(ItemComment)'),
 ('order',R+'item_comments.py','order_by(col(ItemComment.created_at), ','order_by(col(ItemComment.created_at).desc(), '),
 ('limit 100',R+'item_comments.py','le=100)] = 100','le=101)] = 100'),
 ('default limit',R+'item_comments.py','le=100)] = 100','le=100)] = 50'),
 ('201',R+'item_comments.py',', status_code=201)',')'),
 ('archive post',R+'item_comments.py','    require_not_archived(item)\n    comment = ItemComment','    comment = ItemComment'),
 ('archive delete',R+'item_comments.py','    require_not_archived(item)\n    comment = session.get','    comment = session.get'),
 ('other item comment',R+'item_comments.py',' or comment.item_id != id',''),
 ('own check',R+'item_comments.py',' and comment.author_id != current_user.id',' and False'),
 ('add event',R+'item_comments.py','action=ItemAction.comment_added','action=ItemAction.changed'),
 ('remove event',R+'item_comments.py','action=ItemAction.comment_removed','action=ItemAction.changed'),
 ('mail isolation',R+'item_comments.py','    for email_to in emails_to:\n        try:','    try:\n      for email_to in emails_to:'),
 ('prep guard',R+'item_comments.py','        except Exception:\n            logger.exception("Could not prepare','        except KeyError:\n            logger.exception("Could not prepare'),
 ('history filter',R+'items.py','filters.append(col(ItemEvent.action).not_in(crud.COMMENT_ACTIONS))','pass'),
 ('history count',R+'items.py','func.count()).select_from(ItemEvent).where(*filters)','func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)'),
 ('max length','app/models.py','text: str = Field(min_length=1, max_length=2000)','text: str = Field(min_length=1, max_length=2001)'),
 ('blank','app/models.py','if not value.s
... [2063 more characters]
````
<details><summary>result, 253 chars</summary>

````
1 file reformatted, 43 files left unchanged
All checks passed!
Traceback (most recent call last):
  File "/tmp/mut.py", line 43, in <module>
    s=open(p).read(); assert a in s,name
                             ^^^^^^
AssertionError: superuser member
46
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i "s/'crud.get_item_membership(\\\\n        session=session, user=current_user, item=item\\\\n    )','crud.get_item_access(\\\\n        session=session, user=current_user, item=item\\\\n    )'/'crud.get_item_membership(','crud.get_item_access('/" /tmp/mut.py; grep -n "superuser member" /tmp/mut.py; python /tmp/mut.py; git status --short | wc -l
````
<details><summary>result, 352 chars</summary>

````
4: ('superuser member',R+'item_comments.py','crud.get_item_membership(','crud.get_item_access('),
superuser member CAUGHT
no member check CAUGHT
list other items CAUGHT
Traceback (most recent call last):
  File "/tmp/mut.py", line 43, in <module>
    s=open(p).read(); assert a in s,name
                             ^^^^^^
AssertionError: count all
46
````
</details>

**22. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n -A3 "count_statement" app/api/routes/item_comments.py; grep -n -B2 -A2 "comment = ItemComment\|require_not\|except\|wants\|where($" app/api/routes/item_comments.py | head -40
python - <<'EOF'
s=open('/tmp/mut.py').read()
s=s.replace("'select(ItemComment).where(ItemComment.item_id == id)','select(ItemComment)'),","'.select_from(ItemComment)\\n        .where(ItemComment.item_id == id)','.select_from(ItemComment)'),")
s=s.replace("""'    require_not_archived(item)\\n    comment = ItemComment','    comment = ItemComment'""","""'    require_not_archived(item)\\n    comment = ItemComment(','    comment = ItemComment('""")
# skip the three already run; report missing patterns instead of stopping
s=s.replace("s=open(p).read(); assert a in s,name","s=open(p).read()\n    if a not in s: print(name,'MISSING',flush=True); continue\n    if name in ('superuser member','no member check','list other items'): continue")
open('/tmp/mut.py','w').write(s)
EOF
timeout 590 python /tmp/mut.py
````
<details><summary>result, 2123 chars</summary>

````
85:    count_statement = (
86-        select(func.count()).select_from(ItemComment).where(ItemComment.item_id == id)
87-    )
88:    count = session.exec(count_statement).one()
89-    statement = (
90-        select(ItemComment, User)
91-        .join(User, col(User.id) == col(ItemComment.author_id), isouter=True)
7-
8-from app import crud
9:from app.api.deps import CurrentUser, SessionDep, require_not_archived
10-from app.core.config import settings
11-from app.models import (
--
36-    """
37-    The item, if it is the caller's or shared with them. Superusers are no
38:    exception, so this runs before anything that looks at comments.
39-    """
40-    item = (
--
67-                html_content=email_data.html_content,
68-            )
69:        except Exception:
70:            logger.exception("Could not send an item commented email")
71-
72-
--
115-    """
116-    item, _ = get_item_and_membership(session, current_user, id, for_change=True)
117:    require_not_archived(item)
118:    comment = ItemComment(
119-        item_id=item.id, author_id=current_user.id, text=comment_in.text
120-    )
--
143-                commented_by=comment_public.author_name,
144-            )
145:        except Exception:
146:            logger.exception("Could not prepare the item commented emails")
147-    return comment_public
148-
--
161-        session, current_user, id, for_change=True
162-    )
163:    require_not_archived(item)
164-    comment = session.get(ItemComment, comment_id)
165-    if not comment or comment.item_id != id:
count all MISSING
order CAUGHT
limit 100 CAUGHT
default limit CAUGHT
201 CAUGHT
archive post CAUGHT
archive delete CAUGHT
other item comment CAUGHT
own check CAUGHT
add event CAUGHT
remove event CAUGHT
mail isolation *** rc=4
prep guard CAUGHT
history filter CAUGHT
history count CAUGHT
max length CAUGHT
blank CAUGHT
nul CAUGHT
null setting CAUGHT
default on CAUGHT
wants optout CAUGHT
wants self CAUGHT
inactive CAUGHT
commenters all items *** rc=0
owner not told CAUGHT
lost access CAUGHT
mine CAUGHT
share notify CAUGHT
test mail CAUGHT
escape title CAUGHT
footer CAUGHT
````
</details>

Two gaps are left to close. One is a real hole in my tests: no test noticed if commenters on *other* items were mailed. The other two mutations didn't apply cleanly.


**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
p='tests/api/routes/test_item_comments.py'
s=open(p).read()
s=s.replace('''    # Nobody else commented yet: the owner only, and not for their own comment
''','''    # Having commented on another item does not count here
    other = new_item(client, case.as_owner)
    share(client, case.as_owner, other, case.editor)
    comment(client, case.as_editor, other)
    send_email.reset_mock()
    # Nobody else commented yet: the owner only, and not for their own comment
''')
open(p,'w').write(s)
m=open('/tmp/mut.py').read()
a=m.index('M=[')+3; b=m.index('\n]\n',a)
m=m[:a]+"""
 ('count all',R+'item_comments.py','select(ItemComment).where(ItemComment.item_id == id)','select(ItemComment)'),
 ('mail isolation',R+'item_comments.py','            logger.exception("Could not send an item commented email")','            raise'),
 ('commenters all items','app/crud.py','ItemEvent.item_id == item.id, ItemEvent.action','ItemEvent.action'),"""+m[b:]
open('/tmp/mut.py','w').write(m)
EOF
python /tmp/mut.py; ruff format app tests; ruff check app tests; git status --short | wc -l
````
<details><summary>result, 113 chars</summary>

````
count all MISSING
mail isolation CAUGHT
commenters all items CAUGHT
44 files left unchanged
All checks passed!
46
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i "s/'count all',R+'item_comments.py','select(ItemComment).where(ItemComment.item_id == id)','select(ItemComment)'/'count all',R+'item_comments.py','select_from(ItemComment).where(ItemComment.item_id == id)','select_from(ItemComment)'/; s/ ('mail isolation'.*\$//; s/ ('commenters all.*\$//" /tmp/mut.py; python /tmp/mut.py; git status --short | wc -l
cd ..; ursus context --since HEAD --checks
````
<details><summary>result, 6063 chars</summary>

````
count all CAUGHT
46
# Checks of the nodes

(cd backend && pytest tests/api/routes/test_items_sharing.py tests/api/routes/test_item_shares.py)  # DOM-ACCESS
{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}  # DEC-ACCESS
(cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share)  # DEC-MAIL
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html  # MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
  - the sharer is named by display name and their address appears nowhere in subject or body
cd backend && pytest tests/api/routes/test_item_history.py -k read_history  # HIST-01, POL-NEW-API
  - newest first, data/count shape, only this item's events
  - skip and limit page, count is the total
  - limit 101 and negative values are 422, 100 is accepted
  - owner, edit, view and superuser read it; stranger 403; unknown item 404
  - by follows NAMES-01, never an address
  - the history list has at most 100 entries
cd backend && pytest tests/api/routes/test_item_history.py -k 'history_goes or account_deletion' && alembic check  # DM-EVENT
  - rows go with the item; events of a deleted person stay
  - tables match the models
cd backend && pytest tests/api/routes/test_item_archive.py tests/api/routes/test_item_shares.py -k 'only_owner or manage_shares_forbidden'  # POL-OWNER
  - edit and view users get 403 on archive and restore and nothing changes
  - PUT by an edit user cannot set archived_at or owner_id
  - edit users cannot manage other people's shares
cd backend && pytest tests/api/routes/test_item_archive.py -k 'frozen or waits'  # ARCH-03
  - 409 for update, share, change of permission, unshare by owner and by recipient, superusers too, with nothing changed, recorded or mailed
  - 403 and 404 come before 409, and 409 before user or share lookup
  - reading, restoring and deleting still work
  - a change waits for a running archive and is then refused
cd backend && pytest tests/api/routes/test_item_comments.py -k 'superuser'  # POL-COMMENT-PRIVACY
  - a superuser who is not a member gets 403 on list, add and remove, archived or n
... [3563 more characters]
````
</details>

Every property now has a test that notices when it breaks. I'll point the graph's checks at the new tests, then run all the checks.


**25. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
C=tests/api/routes/test_item_comments.py
N=tests/api/routes/test_notifications.py
ursus edit POL-COMMENT-PRIVACY --replace "-k 'superuser'" "-k 'superuser or history_of_comments or lost_access'"
ursus edit POL-NEW-API --verification "cd backend && pytest $C -k 'read_comments or add_comment_answers'" --assert "the comment list refuses limit 101 with 422" --assert "a new comment is answered 201"
ursus edit POL-HISTORY --verification "cd backend && pytest $C -k history_of_comments" --assert "adding and removing a comment are recorded"
ursus edit ARCH-03 --verification "cd backend && pytest $C -k archived" --assert "adding and removing a comment are 409"
ursus edit POL-OWNER --verification "cd backend && pytest $C -k 'remove_comment_own or add_comment_answers or superuser'" --assert "view users comment and remove their own; only the owner removes others'; superuser rights count for nothing"
ursus edit MAIL-01 --verification "cd backend && pytest $N -k 'share'" --assert "none to oneself or to somebody who has switched mail off"
ursus edit DEC-MAIL --verification "cd backend && pytest $C -k mail_problems" --assert "a failing comment mail does not fail commenting"
ursus show DEC-ACCESS --checks
ursus edit DOM-ACCESS --verification "cd backend && pytest $C -k 'refused or superuser or remove_comment'" --assert "comments ignore superuser rights; view users may comment"
ursus check --strict; ursus fmt --check; ursus affected --since HEAD | head -30
cd backend
for k in "$N -k share" "$C -k mail_problems" "$C -k 'remove_comment_own or add_comment_answers or superuser'" "$C -k archived" "$C -k 'superuser or history_of_comments or lost_access'"; do eval "pytest -q -p no:warnings $k" | tail -1; done
pytest -q -p no:warnings | tail -1; mypy app; ty check app; ruff check app tests; ruff format app tests --check; alembic downgrade b7e2d4a91c35 >/dev/null 2>&1 && alembic upgrade head >/dev/null 2>&1; alembic check 2>&1 | tail -1
cd ..; bun run --filter emails lint 2>&1 | tail -2; (command -v typos && typos backend packages specgraph) || echo "typos n/a"
````
<details><summary>result, 2288 chars</summary>

````
edited
edited
edited
edited
edited
edited
edited
# DEC-ACCESS [decision]: One function decides item access

{"kind":"observation","description":"app/crud.py has get_item_access; app/api/routes uses it for every permission check on a single item, with no separate owner_id/is_superuser comparison for items."}
edited
ok: 0 error(s), 0 warning(s)
Changed: DOM-ACCESS, DEC-ACCESS, DEC-MAIL, MAIL-01, HIST-01, DM-EVENT, POL-OWNER, ARCH-03, COMMENTS, MAIL-SETTINGS, POL-COMMENT-PRIVACY, POL-MAIL, DM-COMMENT, CMT-01, CMT-02, CMT-03, CMT-04, HIST-06, CMT-05, PREF-01, PREF-02
Changed, but not in what they say: POL-BACKEND, APP, HISTORY, POL-NEW-API, POL-HISTORY

Not edited, but built on a change. Read each one:
ARCH-01	Archive and restore an item	via DM-EVENT
HIST-02	Creating and changing an item is recorded	via DM-EVENT
HIST-03	Sharing is recorded	via DM-EVENT
HIST-04	Deleting an account records the shares it ends	via DM-EVENT
HIST-05	The history goes with the item; migration	via DM-EVENT
ARCH-02	Listing the archive	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DOM-ACCESS	Item access levels	binds 31 nodes
DEC-ACCESS	One function decides item access	binds 24 nodes
DEC-MAIL	Notification mail is sent in the background and may fail silently	binds SHARE-MAIL, MAIL-02
POL-OWNER	Edit permission covers only title and description	binds 34 nodes
POL-COMMENT-PRIVACY	Superusers learn nothing about other people's comments	binds 34 nodes
POL-MAIL	Mail that people can switch off, and never about their own action	binds 34 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
2 passed, 5 deselected in 1.49s
1 passed, 16 deselected in 1.23s
5 passed, 12 deselected in 5.24s
1 passed, 16 deselected in 0.76s
5 passed, 12 deselected in 4.21s
164 passed in 53.84s
Success: no issues found in 21 source files
All checks passed!
All checks passed!
44 files already formatted
No new upgrade operations detected.
emails lint: Checked 13 files in 6ms. No fixes applied.
emails lint: Exited with code 0
typos n/a
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit DEC-ACCESS --replace "with no separate owner_id/is_superuser comparison for items." "with no separate owner_id/is_superuser comparison for items; the comment routes and the comment history and mail use get_item_membership instead, which ignores superuser rights." 2>&1 || ursus edit DEC-ACCESS --help | head -30
ursus check --strict; ursus fmt --check
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- (minor) Graph: POL-BACKEND is titled "for the sharing work" and was linked to the sharing, history and archive features only, so a new feature is not bound by the backend conventions by itself (DOM-ACCESS and DEC-ACCESS likewise). Wanted them on APP. Did: linked them to COMMENTS (POL-BACKEND also to MAIL-SETTINGS).
- (minor) Guess: the request's privacy rule excepts items "shared with them", and MANAGE-01 lets a superuser share any item with themselves, which then opens its comments. Followed both as written; flagged to the owner.
- (minor) Guess: "nobody gets a mail about something they did themselves" against the superuser test mail to one's own address. Kept sending it (PREF-02).
- (minor) Tool: a long `ursus new --text ... --link constrains:APP` on a behavior failed, and I had hidden its error output myself; re-ran without the link. No change wanted.
EOF
ls .git/hooks | grep -v sample; git add -A; git status --short | grep -c .
git commit -q -F - <<'EOF'
Add comments on items and a switch for notification mail

Comments: GET/POST /items/{id}/comments and DELETE .../{comment_id}, for the
owner and people the item is shared with; superuser rights count for nothing.
Comment history is hidden from superusers who are neither. Comment mail to the
owner and earlier commenters. New user setting email_notifications; mail that
can be switched off says so, and nobody is mailed about their own action.

Open decisions:
- Comment add/remove are recorded in the item history (required by POL-HISTORY), hidden from outside superusers; alternative: not recorded (HIST-06)
- POL-OWNER was "Everything else about it ... is up to the owner and superusers. ... The one exception: anyone may remove their own share"; now comments are a second exception: members add and remove their own, the owner any, superuser rights count for nothing
- DOM-ACCESS was "view may only read" and superusers are `owner`; now view may comment, and for comments only ownership or a share counts (DOM-ACCESS)
- A superuser who shares an item with themselves can then read its comments, as "shared with them" says; alternative: ignore self-made shares (POL-COMMENT-PRIVACY)
- Archived items: comments can be read, adding and removing is 409 (POL-ARCHIVE, CMT-02, CMT-03)
- Comments stay as "Former member" when their author's account is deleted; alternative: delete them (CMT-05)
- Someone whose comment was removed still counts as having commented (CMT-04)
- Deactivated accounts get no comment mail (CMT-04)
- email_notifications is shown only on /users/me and
... [393 more characters]
````
<details><summary>result, 260 chars</summary>

````
edited
ok: 0 error(s), 0 warning(s)
48
 specgraph/nodes/policies/POL-NEW-API.json          |   7 +
 specgraph/nodes/policies/POL-OWNER.json            |   8 +-
 48 files changed, 1640 insertions(+), 37 deletions(-)
ok: 0 of 1 change(s) break the spec/code rule
````
</details>

Comments are built in `backend/`, with the `email_notifications` setting and the comment mail, and committed as one commit with the graph updated to match.

**What you get**
- `GET`, `POST` and `DELETE` for `/items/{id}/comments`, open to the owner and the people the item is shared with. Superuser rights give nothing there (403).
- A mail to the owner and earlier commenters who still have access, naming the item and who wrote, not what.
- `email_notifications` on `/users/me`, on by default. It covers share, comment and test mails, which now end with your sentence.
- Two database migrations, one new mail template, and a fix: a superuser sharing an item with themselves no longer gets a mail about it.

**Check this one against your privacy statement**
A superuser can share any item with themselves (this already existed) and can then read its comments. That fits "shared with them" as you wrote it, and the share shows in the item's history. They can also get into other accounts, for example by setting a new password. If the promise should hold against a superuser who does this on purpose, that needs a separate change.

**What I decided for you**
- **History:** adding and removing comments is recorded, because your history rule covers everything done to an item. Superusers who aren't the owner or shared don't see those entries.
- **Existing rules:** "view may only read" and "only the owner and superusers handle anything beyond title and description" now make an exception for comments.
- **Archived items:** comments can be read, but not added or removed.
- **Deleted accounts:** their comments on other people's items stay, shown as "Former member".
- **Mail:** someone whose comment was removed still counts as an earlier commenter. Deactivated accounts get nothing.
- **Test mail:** it isn't sent to someone who switched mail off, and the response says so. A superuser can still send one to their own address.
- **Setting:** only the account holder sees or changes it.

The commit message lists these under `Open decisions:` if you want to overrule any.

**Checks**

| Check | Result |
|---|---|
| `pytest` (whole backend) | 164 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` (app and tests) | clean |
| `alembic check`, downgrade and upgrade of the new migrations | no differences, both ran |
| Email template lint | clean |
| `ursus check --strict`, `fmt --check`, `sync` | ok |

I also broke the new code on purpose, one rule at a time, to see that a test fails each time. One gap turned up (people who had commented on other items) and now has a test.

I didn't run `typos` (not installed) or the separate `ursus-coherence` review, and the frontend client isn't regenerated, as the project's backend-only rule requires. The work log is in `/work/handoff/worklog.md`.
