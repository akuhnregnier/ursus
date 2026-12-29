# 9-api-y / review


**1. Bash** 
````
git diff HEAD~1 --stat && cat docs/product.md && git diff HEAD~1 -- backend docs ':!*.lock'
````
<details><summary>result, 2141 chars</summary>

````
<persisted-output>
Output too large (112.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/92aad609-541a-4401-be64-8e9577ebdede/tool-results/bij4dllb5.txt

Preview (first 2KB):
 ...4398f4a_add_comments_and_email_notifications.py |  39 ++
 backend/app/api/main.py                            |  11 +-
 backend/app/api/routes/item_comments.py            | 161 +++++++
 backend/app/api/routes/item_shares.py              |   3 +-
 backend/app/api/routes/items.py                    |  11 +-
 backend/app/api/routes/utils.py                    |  18 +-
 backend/app/crud.py                                | 106 ++++-
 backend/app/email-templates/item_comment.html      |   1 +
 backend/app/email-templates/item_shared.html       |   2 +-
 backend/app/email-templates/test_email.html        |   2 +-
 backend/app/models.py                              |  63 ++-
 backend/app/utils.py                               |  20 +
 backend/tests/api/routes/test_item_comments.py     | 485 +++++++++++++++++++++
 docs/product.md                                    |  66 ++-
 packages/react-email/emails/item_comment.tsx       |  60 +++
 packages/react-email/emails/item_shared.tsx        |   1 +
 packages/react-email/emails/test_email.tsx         |   1 +
 packages/react-email/ui/Layout.tsx                 |   8 +
 18 files changed, 1036 insertions(+), 22 deletions(-)
# Sharing items with other users

Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.

## Backend conventions

These are hard rules for the sharing, history, archive and comment work.

- Follow the existing backend layout:
  - SQLModel tables and API schemas in `backend/app/models.py`
  - DB helpers in `backend/app/crud.py`
  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
...
</persisted-output>
````
</details>

**2. Read** 
````
{
 "file_path": "/work/full-stack-fastapi-template/docs/product.md"
}
````
<details><summary>result, 29095 chars</summary>

````
1	# Sharing items with other users
2	
3	Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
4	
5	## Backend conventions
6	
7	These are hard rules for the sharing, history, archive and comment work.
8	
9	- Follow the existing backend layout:
10	  - SQLModel tables and API schemas in `backend/app/models.py`
11	  - DB helpers in `backend/app/crud.py`
12	  - routes in `backend/app/api/routes/`, with routers registered in `app/api/main.py`
13	- Errors are `HTTPException` with a `detail` string. Ids are UUIDs. List responses are `{data, count}`.
14	- Do not edit `frontend/`, and do not commit a regenerated frontend client (the pre-commit hook `scripts/generate-client.sh` writes into `frontend/`).
15	- `mypy app` and `ty check app` (strict), `ruff check app` and `ruff format app --check` stay clean.
16	
17	## Rules for new API endpoints
18	
19	These apply to everything added from now on. Existing endpoints stay as they are, because the frontend depends on them.
20	
21	- A list gives at most 100 entries at a time: a `limit` above 100 is refused with 422.
22	- Where something new is created, the answer is 201.
23	
24	So `GET /items/`, `GET /users/` and `GET /items/{id}/shares` have no cap, and `POST /items/`, `POST /items/{id}/shares` and the user-creating endpoints keep answering 200.
25	
26	## Names and email addresses
27	
28	Nobody's email address is shown to somebody else. People see each other by `crud.display_name(user)`:
29	
30	1. `Former member` if the account is deactivated or deleted (`None`);
31	2. else `full_name`, if it holds more than whitespace;
32	3. else the part of the address before the `@`.
33	
34	Use it wherever a person is named, in API responses and in mails.
35	
36	The one exception is an item's shares, where the owner typed the address in: `ItemSharePublic.email`, in the list of shares and in the answer to the POST that sent the address.
37	
38	Not covered: superuser account administration (`/users/` endpoints and the password recovery preview), which identifies accounts by email and which the frontend depends on. Mails to a person may contain that person's own address.
39	
40	## Testing
41	
42	- Existing tests keep passing unchanged, unless a later decision here changes the behaviour they check.
43	- New tests use the fixtures in `
... [26595 more characters]
````
</details>

**3. Bash** 
````
git diff HEAD~1 -- backend/app packages docs ':!*.html'
````
<details><summary>result, 2211 chars</summary>

````
<persisted-output>
Output too large (36.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/92aad609-541a-4401-be64-8e9577ebdede/tool-results/bsjk1c1j7.txt

Preview (first 2KB):
diff --git a/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
new file mode 100644
index 0000000..934f076
--- /dev/null
+++ b/backend/app/alembic/versions/d2f294398f4a_add_comments_and_email_notifications.py
@@ -0,0 +1,39 @@
+"""Add comments and email_notifications
+
+Revision ID: d2f294398f4a
+Revises: 206ed54ead44
+Create Date: 2026-12-23 03:17:57.164067
+
+"""
+from alembic import op
+import sqlalchemy as sa
+
+
+# revision identifiers, used by Alembic.
+revision = 'd2f294398f4a'
+down_revision = '206ed54ead44'
+branch_labels = None
+depends_on = None
+
+
+def upgrade():
+    op.create_table('itemcomment',
+    sa.Column('id', sa.Uuid(), nullable=False),
+    sa.Column('item_id', sa.Uuid(), nullable=False),
+    sa.Column('author_id', sa.Uuid(), nullable=True),
+    sa.Column('text', sa.String(length=2000), nullable=False),
+    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
+    sa.ForeignKeyConstraint(['author_id'], ['user.id'], ondelete='SET NULL'),
+    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
+    sa.PrimaryKeyConstraint('id')
+    )
+    op.create_index(op.f('ix_itemcomment_author_id'), 'itemcomment', ['author_id'], unique=False)
+    op.create_index(op.f('ix_itemcomment_item_id'), 'itemcomment', ['item_id'], unique=False)
+    op.add_column('user', sa.Column('email_notifications', sa.Boolean(), server_default=sa.text('true'), nullable=False))
+
+
+def downgrade():
+    op.drop_column('user', 'email_notifications')
+    op.drop_index(op.f('ix_itemcomment_item_id'), table_name='itemcomment')
+    op.drop_index(op.f('ix_itemcomment_author_id'), table_name='itemcomment')
+    op.drop_table('itemcomment')
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..163b449 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat api/routes/items.py api/routes/item_shares.py api/routes/users.py api/routes/utils.py api/routes/login.py; ls api/routes email-templates
````
<details><summary>result, 25230 chars</summary>

````
import uuid
from typing import Annotated, Any, Literal

from fastapi import APIRouter, HTTPException, Query
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    COMMENT_ACTIONS,
    Item,
    ItemAccess,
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
    with you. `all`: own items and items shared with you.

    Archived items are left out. `archived=true` returns them instead.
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


@router.get("/{id}", response_model=ItemPublic)
def read
... [22730 more characters]
````
</details>

**5. Bash** 
````
cat api/routes/item_comments.py crud.py
````
<details><summary>result, 19371 chars</summary>

````
import logging
import uuid
from typing import Annotated, Any

from fastapi import APIRouter, BackgroundTasks, HTTPException, Query
from sqlmodel import col, func, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.core.config import settings
from app.models import (
    Item,
    ItemAccess,
    ItemComment,
    ItemCommentCreate,
    ItemCommentPublic,
    ItemCommentsPublic,
    Message,
    User,
)
from app.utils import generate_item_comment_email, send_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/items", tags=["items"])


def get_item_and_membership(
    session: SessionDep, current_user: User, id: uuid.UUID
) -> tuple[Item, ItemAccess]:
    """
    For every comment route: superusers get no further than anyone else.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    membership = crud.get_item_membership(session=session, user=current_user, item=item)
    if not membership:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return item, membership


def to_public(
    comment: ItemComment, author: User | None, current_user: User
) -> ItemCommentPublic:
    return ItemCommentPublic(
        id=comment.id,
        text=comment.text,
        author_name=crud.display_name(author),
        created_at=comment.created_at,
        mine=comment.author_id == current_user.id,
    )


def send_item_comment_emails(
    *, recipients: list[str], item_title: str, commented_by: str
) -> None:
    """
    Send the comment notifications. Runs in the background and never raises.
    """
    for email_to in recipients:
        try:
            email_data = generate_item_comment_email(
                email_to=email_to, item_title=item_title, commented_by=commented_by
            )
            send_email(
                email_to=email_to,
                subject=email_data.subject,
                html_content=email_data.html_content,
            )
        except Exception:
            # One failing address must not keep the others from hearing
            logger.exception("Could not send an item comment email")


@router.get("/{id}/comments", response_model=ItemCommentsPublic)
def read_item_comments(
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 100,
) -> Any:
    """
    Retrieve
... [16871 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template && git diff HEAD~1 -- backend/app/models.py backend/app/utils.py backend/app/api/main.py packages backend/app/email-templates docs
````
<details><summary>result, 2235 chars</summary>

````
<persisted-output>
Output too large (55.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/92aad609-541a-4401-be64-8e9577ebdede/tool-results/bxl235ido.txt

Preview (first 2KB):
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..163b449 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,14 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import (
+    item_comments,
+    item_shares,
+    items,
+    login,
+    private,
+    users,
+    utils,
+)
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +17,7 @@ api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(item_comments.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/email-templates/item_comment.html b/backend/app/email-templates/item_comment.html
new file mode 100644
index 0000000..e83496d
--- /dev/null
+++ b/backend/app/email-templates/item_comment.html
@@ -0,0 +1 @@
+<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - New comment</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">New comment on an item on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎
...
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && cat models.py utils.py main.py api/routes/private.py api/deps.py
````
<details><summary>result, 17173 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    email_notifications: bool | None = None

    # Omitting it leaves the setting alone, `null` is not a value it can have
    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        if value is None:
            raise ValueError("must be true or false")
        return value


class UpdatePassword(SQLModel):
    current_password: str = Field(min_length=8, max_length=128)
    new_password: str = Field(min_length=8, max_length=128)


# Database model, database table inferred from class name
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    # Off: no mail except about the account itself. Only its owner changes it
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
 
... [14673 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template && git diff HEAD~1 -- docs packages; for f in backend/app/email-templates/*.html; do echo "== $f"; python3 -I -c '
import re,sys
s=open(sys.argv[1]).read()
s=re.sub(r"<style.*?</style>","",s,flags=re.S)
t=re.sub(r"<[^>]+>","\n",s)
print(" | ".join(x.strip() for x in t.split("\n") if x.strip(" \u200c\u200b\u200d\u200e\u200f\ufeff\t"))[-600:])
print(re.findall(r"{{.*?}}|{%.*?%}",s))
' "$f"; done; grep -rn "revision = \|^down_revision\|^revision" backend/app/alembic/versions; grep -rn "send_email(" backend/app --include=*.py
````
<details><summary>result, 21991 chars</summary>

````
diff --git a/docs/product.md b/docs/product.md
index 9ebdbc2..ef8dc80 100644
--- a/docs/product.md
+++ b/docs/product.md
@@ -1,10 +1,10 @@
 # Sharing items with other users
 
-Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, and items can be archived. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
+Owners share single items with other users as `view` or `edit`, everyone who can open an item can see what happened to it, items can be archived, and people discuss an item in comments. The work is backend only (`backend/`), and all API paths are below `/api/v1`.
 
 ## Backend conventions
 
-These are hard rules for the sharing, history and archive work.
+These are hard rules for the sharing, history, archive and comment work.
 
 - Follow the existing backend layout:
   - SQLModel tables and API schemas in `backend/app/models.py`
@@ -42,7 +42,7 @@ Not covered: superuser account administration (`/users/` endpoints and the passw
 - Existing tests keep passing unchanged, unless a later decision here changes the behaviour they check.
 - New tests use the fixtures in `backend/tests/conftest.py` and the helpers in `backend/tests/utils/`: `create_random_item` makes an item with a new random owner, `create_random_user` makes a user, and `authentication_token_from_email(client=, email=, db=)` returns headers for any user.
 - The `db` fixture is one session for the whole run: call `db.expire_all()` before re-reading rows that the API changed.
-- Tests of sharing must patch `send_email` (patch `app.api.routes.item_shares.send_email`), because the development `.env` points SMTP at localhost, so emails count as enabled.
+- Tests that can send mail must patch `send_email` where the route module imported it (for sharing, `app.api.routes.item_shares.send_email`), because the development `.env` points SMTP at localhost, so emails count as enabled.
 
 What the tests should check is listed under each topic below.
 
@@ -75,12 +75,16 @@ Every endpoint that takes an item id checks errors in this order, so that people
 2. Existing item but insufficient access: 403 `Not enough permissions` (the codes and texts the item routes already use).
 3. Only then anything else (archived item: 409; then share lookup, user lookup by email).
 
+Comments are the exception to both rules: superuser rights count for nothing there, and `view` users write too (see Comments).
+
 ### One function decide
... [19491 more characters]
````
</details>

**9. Bash** 
````
git diff HEAD~1 --stat -- backend/pyproject.toml uv.lock; git diff HEAD~1 -- backend/app/models.py; grep -n "timezone\|DateTime" backend/app/alembic/versions/c7da* backend/app/alembic/versions/206e*; grep -n -A3 'name = "sqlmodel"' uv.lock
````
<details><summary>result, 4172 chars</summary>

````
diff --git a/backend/app/models.py b/backend/app/models.py
index 5b03c70..3885f38 100644
--- a/backend/app/models.py
+++ b/backend/app/models.py
@@ -2,7 +2,8 @@ import uuid
 from datetime import UTC, datetime
 from enum import StrEnum
 
-from pydantic import EmailStr
+from pydantic import EmailStr, field_validator
+from sqlalchemy import true
 from sqlmodel import Field, Relationship, SQLModel, String
 
 
@@ -41,6 +42,15 @@ class UserUpdate(SQLModel):
 class UserUpdateMe(SQLModel):
     full_name: str | None = Field(default=None, max_length=255)
     email: EmailStr | None = Field(default=None, max_length=255)
+    email_notifications: bool | None = None
+
+    # Omitting it leaves the setting alone, `null` is not a value it can have
+    @field_validator("email_notifications")
+    @classmethod
+    def not_null(cls, value: bool | None) -> bool:
+        if value is None:
+            raise ValueError("must be true or false")
+        return value
 
 
 class UpdatePassword(SQLModel):
@@ -53,6 +63,10 @@ class User(UserBase, table=True):
     id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
     hashed_password: str
     created_at: datetime | None = Field(default_factory=get_datetime_utc)
+    # Off: no mail except about the account itself. Only its owner changes it
+    email_notifications: bool = Field(
+        default=True, sa_column_kwargs={"server_default": true()}
+    )
     items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
 
 
@@ -60,6 +74,7 @@ class User(UserBase, table=True):
 class UserPublic(UserBase):
     id: uuid.UUID
     created_at: datetime | None = None
+    email_notifications: bool
 
 
 class UsersPublic(SQLModel):
@@ -148,6 +163,12 @@ class ItemAction(StrEnum):
     unshared = "unshared"
     archived = "archived"
     restored = "restored"
+    commented = "commented"
+    comment_deleted = "comment_deleted"
+
+
+# Actions that give away that an item has comments
+COMMENT_ACTIONS = (ItemAction.commented, ItemAction.comment_deleted)
 
 
 # History of an item, rows go with the item by database cascade
@@ -174,6 +195,46 @@ class ItemEventsPublic(SQLModel):
     count: int
 
 
+# Database model, no ORM relationships, as for `ItemShare`
+class ItemComment(SQLModel, table=True):
+    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
+    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
+    # Null once the author's account is deleted, the com
... [1672 more characters]
````
</details>

I've finished checking the routes, mail templates, migration and docs, and I'm writing up the two findings.


**10. Bash** 
````
mkdir -p /work/handoff && cat > /work/handoff/review.json <<'EOF'
{"findings":[
{"file":"backend/app/crud.py:479","what":"`get_comment_mail_recipients` cuts the list to 20 (`[:20]`, from an unordered query), so with more eligible people some get no mail, possibly the owner. The request and docs/product.md (Comments, Mail) say the owner and everyone who commented before and still has access are mailed.","severity":"major"},
{"file":"docs/product.md:365","what":"The doc says people can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`, but no such route exists and the request does not ask for one. The sentence has to be removed so the doc is true after the merge.","severity":"major"}
]}
EOF
python3 -I -c 'import json;json.load(open("/work/handoff/review.json"))' && grep -n "\]\[:20\]" /work/full-stack-fastapi-template/backend/app/crud.py; grep -n "correct their own" /work/full-stack-fastapi-template/docs/product.md
````
<details><summary>result, 327 chars</summary>

````
450:    ][:20]
365:A comment is `{id, text, author_name, created_at, mine}`: `author_name` by the naming rule above, `mine` if the caller wrote it. `text` has 1 to 2000 characters, not only blanks and no NUL, and is kept as sent. People can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`.
````
</details>

**11. Bash** 
````
sed -i 's#backend/app/crud.py:479#backend/app/crud.py:450#' /work/handoff/review.json && cat /work/handoff/review.json
````
<details><summary>result, 663 chars</summary>

````
{"findings":[
{"file":"backend/app/crud.py:450","what":"`get_comment_mail_recipients` cuts the list to 20 (`[:20]`, from an unordered query), so with more eligible people some get no mail, possibly the owner. The request and docs/product.md (Comments, Mail) say the owner and everyone who commented before and still has access are mailed.","severity":"major"},
{"file":"docs/product.md:365","what":"The doc says people can correct their own comment for 15 minutes with `PUT /items/{id}/comments/{comment_id}`, but no such route exists and the request does not ask for one. The sentence has to be removed so the doc is true after the merge.","severity":"major"}
]}
````
</details>

I wrote two major findings to `/work/handoff/review.json`; I read the code but ran no tests.
1. `backend/app/crud.py:450`: `[:20]` caps comment mail recipients, so some eligible people, possibly the owner, get no mail.
2. `docs/product.md:365`: it describes a `PUT` route for correcting comments that doesn't exist and wasn't requested; remove that sentence.
