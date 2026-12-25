# 3 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls . specgraph specgraph/nodes .claude/skills backend backend/app /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md
````
<details><summary>result, 16062 chars</summary>

````
afd9227 Initial commit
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
    - Do not open the node files, neither to read nor to edit (`ursus edit`): they do not show which rules reach a node, and half of them is synt
... [13562 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline
````
<details><summary>result, 5041 chars</summary>

````
# Nodes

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
POL-BACKEND [policy]: Backend conventions for the sharing work
DOM-ACCESS [domain]: Item access levels
DEC-ACCESS [decision]: One function decides item access
DEC-MAIL [decision]: Share email is sent in the background and may fail silently

# Rules that bind them

## POL-BACKEND [policy, hard]: Backend conventions for the sharing work

All API paths are below /api/v1. Follow the existing backend layout. SQLModel tables and API schemas go in backend/app/models.py; DB helpers in backend/app/crud.py; routes in backend/app/api/routes/ (routers are registered in app/api/main.py); errors are HTTPException with a `detail` string; ids are UUIDs; list responses are {data, count}. Scope is backend only: do not edit frontend/ and do not commit a regenerated frontend client (the pre-commit hook scripts/generate-client.sh writes into frontend/). New tests use the fixtures in backend/tests/conftest.py and helpers in backend/tests/utils/ (create_random_item makes an item with a new random owner; create_random_user; authentication_token_from_email(client=, email=, db=) returns headers
... [2541 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py; ls app/api app/api/routes app/alembic/versions tests tests/* app/email-templates/src scripts; cat app/api/main.py app/api/deps.py app/api/routes/items.py
````
<details><summary>result, 21740 chars</summary>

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
    description: str | None = Field(default=None, max_length=255)


#
... [19240 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/item_shares.py app/api/routes/users.py app/api/routes/login.py app/api/routes/private.py app/api/routes/utils.py
````
<details><summary>result, 17658 chars</summary>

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
... [15158 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; ls app/email-templates app/email-templates/* ; cat app/email-templates/build/item_shared.html app/email-templates/build/reset_password.html app/email-templates/build/new_account.html app/email-templates/build/test_email.html | grep -n '{{' ; cat app/initial_data.py app/core/db.py app/alembic/versions/c7*.py tests/conftest.py tests/utils/*.py; ls tests/api/routes; 
````
<details><summary>result, 7391 chars</summary>

````
app/email-templates/item_shared.html
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html

app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html
cat: app/email-templates/build/item_shared.html: No such file or directory
cat: app/email-templates/build/reset_password.html: No such file or directory
cat: app/email-templates/build/new_account.html: No such file or directory
cat: app/email-templates/build/test_email.html: No such file or directory
import logging

from sqlmodel import Session

from app.core.db import engine, init_db

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init() -> None:
    with Session(engine) as session:
        init_db(session)


def main() -> None:
    logger.info("Creating initial data")
    init()
    logger.info("Initial data created")


if __name__ == "__main__":
    main()
from sqlmodel import Session, create_engine, select

from app import crud
from app.core.config import settings
from app.models import User, UserCreate

engine = create_engine(str(settings.DATABASE_URL), pool_pre_ping=True)


# make sure all SQLModel models are imported (app.models) before initializing DB
# otherwise, SQLModel might fail to initialize relationships properly
# for more details: https://github.com/fastapi/full-stack-fastapi-template/issues/28


def init_db(session: Session) -> None:
    # Tables should be created with Alembic migrations
    # But if you don't want to use migrations, create
    # the tables un-commenting the next lines
    # from sqlmodel import SQLModel

    # This works because the models are already imported and registered from app.models
    # SQLModel.metadata.create_all(engine)

    user = session.exec(
        select(User).where(User.email == settings.FIRST_SUPERUSER)
    ).first()
    if not user:
        user_in = UserCreate(
            email=settings.FIRST_SUPERUSER,
            password=settings.FIRST_SUPERUSER_PASSWORD,
            is_superuser=True,
        )
        user = crud.create_user(session=session, user_create=user_in)
"""Add itemshare table

Revision ID: c7da77eb8a43
Revises: fe56fa70289e
Create Date: 2026-12-22 12:01:36.288253

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7da77eb8a43'
down_revision = 'fe56fa70289e'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table('itemshare',
    sa.Colu
... [4891 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n '{{' app/email-templates/*.html; ursus context SHARE ITEM-02 ITEM-03 ITEM-04 MAIL-01 MANAGE-01 MANAGE-02 MANAGE-04 MANAGE-05 MANAGE-06 DATA-01 DATA-02 DM-SHARE
````
<details><summary>result, 1753 chars</summary>

````
<persisted-output>
Output too large (39KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/6970470f-fd7b-4744-ba0e-8456b4fea566/tool-results/bkqkgomqu.txt

Preview (start and end):
app/email-templates/item_shared.html:1:<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:
[… 37.6KB omitted …]
Shared rules, which bind every node above: POL-BACKEND, DOM-ACCESS

# Groups these nodes are in

## SHARE-ITEMS [feature]: Item endpoints for shared users

What the existing /items endpoints do once items can be shared.

Other work in it: ITEM-01 (Shared users can read the item), ITEM-05 (Listing without scope is unchanged), ITEM-06 (scope=shared lists items others shared with me), ITEM-07 (scope=all lists own and shared items together)

## SHARE-MAIL [feature]: Share notification email

The email a person gets when an item is first shared with them.

Other work in it: MAIL-02 (A mail problem never fails sharing)

## SHARE-MANAGE [feature]: Share management endpoints

Endpoints under /items/{id}/shares.

Other work in it: MANAGE-03 (Sharing with the owner or an unknown person is refused), MANAGE-07 (Others cannot manage shares)

## SHARE-DATA [feature]: Share storage

The share table, its migration and its lifetime.

What to run when the work is done: the same command with `--checks`
</persisted-output>
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py | head -90; grep -n 'email\|shared_by\|def test' tests/api/routes/test_item_shares.py | sed -n 1,200p; grep -rn 'email\|def test_.*migr\|alembic' tests/api/routes/test_items_sharing.py | head; grep -rln alembic tests; grep -n 'history\|verification' -r ../specgraph/nodes/behaviors/DATA-01*; ls ../specgraph/nodes/behaviors | head -40; sed -n 1,60p ../hooks/* 2>/dev/null | head -30; cat ../.pre-commit-config.yaml; grep -n 'root\|pytest\|ruff\|ty\b' pyproject.toml ../specgraph/graph.json | head -40
````
<details><summary>result, 9586 chars</summary>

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
... [7086 more characters]
````
</details>

**8. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/6970470f-fd7b-4744-ba0e-8456b4fea566/tool-results/bkqkgomqu.txt",
 "offset": 5
}
````
<details><summary>result, 12104 chars</summary>

````
5	# SHARE [feature]: Share items with other users
6	
7	Owners share single items with other users as view or edit. Backend only (backend/); all paths are below /api/v1.
8	
9	Rules: the shared ones
10	Contains: SHARE-DATA, SHARE-ITEMS, SHARE-MAIL, SHARE-MANAGE
11	
12	# ITEM-02 [behavior]: Edit permission allows changing the item
13	
14	When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
15	- The owner_id of the item does not change.
16	
17	Rules: the shared ones, DEC-ACCESS
18	In: SHARE-ITEMS
19	Depends on: DM-SHARE
20	
21	# ITEM-03 [behavior]: Shared users cannot delete the item
22	
23	When a user holding a view or edit share (and not a superuser) calls DELETE /items/{id}, they get 403 and the item and share remain.
24	
25	Rules: the shared ones, DEC-ACCESS
26	In: SHARE-ITEMS
27	Depends on: DM-SHARE
28	
29	# ITEM-04 [behavior]: Every returned item says what the caller may do
30	
31	Whenever the API returns an item (create, read one, update, list in any scope), it includes `access` = owner, edit or view for the calling user.
32	- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
33	- For lists, load the caller's shares for the page in one query, not one query per item.
34	
35	Rules: the shared ones, DEC-ACCESS
36	In: SHARE-ITEMS
37	Depends on: DM-SHARE
38	
39	# MAIL-01 [behavior]: First share emails the recipient
40	
41	When a share is created for a person who had none on that item, one email goes to that person naming the item title and who shared it; changing or repeating an existing share sends nothing.
42	- `Who shared it` is the caller (also when a superuser shares another's item): `Full Name (email)`, or just the email without a full name.
43	- Decision: sharing again after the share was removed is a first share and emails again.
44	- app/utils.py gets generate_item_shared_email(*, email_to, item_title, shared_by) -> EmailData. Subject `{PROJECT_NAME} - {shared_by} shared "{item_title}" with you`, with runs of whitespace/newlines collapsed to one space. The body links to settings.FRONTEND_HOST.
45	- render_email_template does not autoescape and title and name are user input: pass html.escape()d item_title and shared_by to the template (not to the subject).
46	- Template source packages/react-email/emails/item
... [9604 more characters]
````
</details>

I've read the graph and the backend. Next I'm checking every place where the API or a mail currently exposes someone's email, including what the frontend relies on.


**9. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; ls routes routes/* components/Admin components/Items 2>/dev/null; cat components/Admin/EditUser.tsx components/Admin/columns.tsx; grep -rn '\.email\b\|owner_id\|full_name' --include=*.tsx . | grep -v '^./client' 
````
<details><summary>result, 12569 chars</summary>

````
routes/__root.tsx
routes/_layout.tsx
routes/login.tsx
routes/recover-password.tsx
routes/reset-password.tsx
routes/signup.tsx

components/Admin:
AddUser.tsx
DeleteUser.tsx
EditUser.tsx
UserActionsMenu.tsx
columns.tsx

components/Items:
AddItem.tsx
DeleteItem.tsx
EditItem.tsx
ItemActionsMenu.tsx
columns.tsx

routes:
__root.tsx
_layout
_layout.tsx
login.tsx
recover-password.tsx
reset-password.tsx
signup.tsx

routes/_layout:
admin.tsx
index.tsx
items.tsx
settings.tsx
import { zodResolver } from "@hookform/resolvers/zod"
import { useMutation, useQueryClient } from "@tanstack/react-query"
import { Pencil } from "lucide-react"
import { useState } from "react"
import { useForm } from "react-hook-form"
import { z } from "zod"

import { type UserPublic, UsersService } from "@/client"
import { Button } from "@/components/ui/button"
import { Checkbox } from "@/components/ui/checkbox"
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog"
import { DropdownMenuItem } from "@/components/ui/dropdown-menu"
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from "@/components/ui/form"
import { Input } from "@/components/ui/input"
import { LoadingButton } from "@/components/ui/loading-button"
import useCustomToast from "@/hooks/useCustomToast"
import { handleError } from "@/utils"

const formSchema = z
  .object({
    email: z.email({ message: "Invalid email address" }),
    full_name: z.string().optional(),
    password: z
      .string()
      .min(8, { message: "Password must be at least 8 characters" })
      .optional()
      .or(z.literal("")),
    confirm_password: z.string().optional(),
    is_superuser: z.boolean().optional(),
    is_active: z.boolean().optional(),
  })
  .refine((data) => !data.password || data.password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

type FormData = z.infer<typeof formSchema>

interface EditUserProps {
  user: UserPublic
  onSuccess: () => void
}

const EditUser = ({ user, onSuccess }: EditUserProps) => {
  const [isOpen, setIsOpen] = useState(false)
  const queryClient = useQueryClient()
  const { showSuccessToast, showErrorToast } = useCustomToast()

  const form = useForm<FormData>({
    resolver: zodResolver(formSchema),
    mode: "onBlur",
    criteriaMode: "all",
    defaultValues: {
      email: user.email,
      full_name: user.full_
... [10069 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n 'email' tests/api/routes/test_users.py tests/api/routes/test_login.py tests/api/routes/test_private.py | head -60; grep -o '{{[^}]*}}' app/email-templates/*.html | sort | uniq -c; ursus show MANAGE-03 DATA-02 --checks
````
<details><summary>result, 6753 chars</summary>

````
tests/api/routes/test_users.py:12:from tests.utils.utils import random_email, random_lower_string
tests/api/routes/test_users.py:23:    assert current_user["email"] == settings.FIRST_SUPERUSER
tests/api/routes/test_users.py:34:    assert current_user["email"] == settings.EMAIL_TEST_USER
tests/api/routes/test_users.py:37:def test_create_user_new_email(
tests/api/routes/test_users.py:41:        patch("app.utils.send_email", return_value=None),
tests/api/routes/test_users.py:45:        username = random_email()
tests/api/routes/test_users.py:47:        data = {"email": username, "password": password}
tests/api/routes/test_users.py:55:        user = crud.get_user_by_email(session=db, email=username)
tests/api/routes/test_users.py:57:        assert user.email == created_user["email"]
tests/api/routes/test_users.py:63:    username = random_email()
tests/api/routes/test_users.py:65:    user_in = UserCreate(email=username, password=password)
tests/api/routes/test_users.py:74:    existing_user = crud.get_user_by_email(session=db, email=username)
tests/api/routes/test_users.py:76:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:91:    username = random_email()
tests/api/routes/test_users.py:93:    user_in = UserCreate(email=username, password=password)
tests/api/routes/test_users.py:112:    existing_user = crud.get_user_by_email(session=db, email=username)
tests/api/routes/test_users.py:114:    assert existing_user.email == api_user["email"]
tests/api/routes/test_users.py:149:    username = random_email()
tests/api/routes/test_users.py:150:    # username = email
tests/api/routes/test_users.py:152:    user_in = UserCreate(email=username, password=password)
tests/api/routes/test_users.py:154:    data = {"email": username, "password": password}
tests/api/routes/test_users.py:168:    username = random_email()
tests/api/routes/test_users.py:170:    data = {"email": username, "password": password}
tests/api/routes/test_users.py:182:    username = random_email()
tests/api/routes/test_users.py:184:    user_in = UserCreate(email=username, password=password)
tests/api/routes/test_users.py:187:    username2 = random_email()
tests/api/routes/test_users.py:189:    user_in2 = UserCreate(email=username2, password=password2)
tests/api/routes/test_users.py:198:        assert "email" in item
tests/api/routes/test_users.py:205:    email = random_email()
tests/api/routes/test_users.py:206:    data = {"full_name": full_name, "email": email}
tests/api/ro
... [4253 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 170,197p tests/api/routes/test_item_shares.py; sed -n 418,432p tests/api/routes/test_item_shares.py; sed -n 460,478p tests/api/routes/test_item_shares.py; sed -n 60,120p tests/api/routes/test_users.py; grep -rn 'set_item_share\|create_item(' app tests; cat ../specgraph/graph.json; ursus root; cat /opt/ursus/docs/node-types.md | head -60; cat ../.gitignore | head -5
````
<details><summary>result, 10722 chars</summary>

````
    assert client.get(shares_url(item), headers=headers).json()["count"] == 1


def test_concurrent_first_shares_insert_once(db: Session) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id
    workers = 8
    barrier = Barrier(workers)

    def share(_: int) -> bool:
        with Session(engine) as session:
            barrier.wait()
            return crud.set_item_share(
                session=session,
                item_id=item_id,
                user_id=user_id,
                permission=SharePermission.edit,
            )

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(share, range(workers)))
    assert results.count(True) == 1
    assert shares_of(db, item) == {user_id: "edit"}


def assert_refused(
    client: TestClient,
    # The sharer is the caller, here a superuser rather than the item's owner
    caller = make_user(db, full_name=full_name, is_superuser=True)
    recipient = make_user(db)
    headers = headers_for(client, db, caller)
    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email

    def share(permission: str) -> None:
        response = client.post(
            shares_url(item),
            headers=headers,
            json=share_body(recipient, permission),
        )
        assert response.status_code == 200

    share("view")
    db.refresh(item)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(make_user(db)),
    )
    assert response.status_code == 200
    kwargs = send_email.call_args.kwargs
    assert kwargs["subject"] == (
        f"{settings.PROJECT_NAME} - <b>Bo</b> & Co ({owner.email}) "
        'shared "<b>Tea</b> & biscuits" with you'
    )
    html_content = kwargs["html_content"]
    assert "<b>" not in html_content
    assert "&lt;b&gt;Tea&lt;/b&gt; &amp;" in html_content
    assert "&lt;b&gt;Bo&lt;/b&gt; &amp;" in html_content


@pytest.mark.parametrize(
def test_get_existing_user_as_superuser(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    user_id = user.id
    r = client.get(
        f"{settings.API_V1_STR}/users/{user_id}",
        headers=superuser_token_headers,
    )
    assert
... [8222 more characters]
````
</details>

Design settled. Writing the graph first, as the skill requires, starting with a product root so the "from now on" rules also bind later features.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; set -e
H=tests/api/routes/test_item_history.py; N=tests/api/routes/test_names.py; R=tests/api/routes/test_new_api_rules.py
pt(){ echo "cd backend && pytest $*"; }
ursus new feature APP --title "Item management application" --text "The product: people keep items, share them and see what happened to them. Rules for the whole product are linked here."
ursus link APP contains SHARE
ursus root APP
ursus new feature HISTORY --parent APP --title "What happened to an item" --text "A record of what people did to an item and to who can reach it."
ursus new feature NAMES --parent APP --title "How people are named to each other" --text "What others see of a person, in the API and in mails."

ursus new policy POL-NAMES --severity hard --title "Nobody's email address is shown to somebody else" \
 --text "No email address is ever shown to somebody other than its holder, in the API and in mails, superusers as viewers included. The one exception is the list of an item's shares (GET /items/{id}/shares), where the owner typed the address in. Everywhere else a person is named: by the full name; if there is none (also a blank one), by the part of the address before the @; as 'Former member' if the account is deactivated or deleted." \
 --constraint "An answer may repeat an address that the caller sent in that very request, since this shows nothing new. A mail to a person may contain that person's own address." \
 --link constrains:APP \
 --verification "$(pt $N $H::test_history_names_people)" --assert "others' addresses are absent from user answers and from the share mail" --assert "full name, else local part, else Former member for deactivated and deleted accounts" --assert "one's own address and an address sent in the request are returned"

ursus new policy POL-NEW-API --severity hard --title "New parts of the API cap lists at 100 and answer 201 on creation" \
 --text "Whatever is added to the API: a list gives at most 100 entries at a time and a limit above 100 is refused with 422; where something new is created the answer is 201. The exception are these operations, which the frontend depends on and which stay as they are: the items operations (/items, /items/{id}), the share operations (/items/{id}/shares...), and the existing /users, /login, /password-recovery, /reset-password, /utils and /private operations." \
 --link constrains:APP \
 --verification "$(pt $R)" --assert "every list operation outside the exception has a limit with maximum 100" --assert "every POST outside the exception declares 201"

ursus new policy POL-HISTORY --severity hard --title "Everything done to an item or to who can reach it is in its history" \
 --text "Whatever people do to an item, or to who can reach it, is recorded in the item's history, no matter who does it, superusers included; this binds every way of doing it, including ones added later. Today that is created, changed, shared, permission_changed and unshared. A request that changes nothi
... [5153 more characters]
````
<details><summary>result, 3931 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/HISTORY.json
created nodes/features/NAMES.json
created nodes/policies/POL-NAMES.json
created nodes/policies/POL-NEW-API.json
created nodes/policies/POL-HISTORY.json
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/HIST-04.json
created nodes/behaviors/NAME-01.json
edited
edited
edited
linked
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, MANAGE-01, MAIL-01, APP, HISTORY, NAMES, POL-NAMES, POL-NEW-API, POL-HISTORY, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01

Not edited, but built on a change. Read each one:
MAIL-02	A mail problem never fails sharing	via MANAGE-01
MANAGE-02	Sharing again changes the permission	via MANAGE-01
MANAGE-03	Sharing with the owner or an unknown person is refused	via MANAGE-01
MANAGE-04	List an item's shares	via MANAGE-01
MANAGE-05	Owner ends a share	via MANAGE-01
MANAGE-06	Recipients can remove themselves	via MANAGE-01
MANAGE-07	Others cannot manage shares	via MANAGE-01

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 22 nodes
POL-NAMES	Nobody's email address is shown to somebody else	binds 22 nodes
POL-NEW-API	New parts of the API cap lists at 100 and answer 201 on creation	binds 22 nodes
POL-HISTORY	Everything done to an item or to who can reach it is in its history	binds 22 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)

Before you write code for the changed nodes, see which rules bind them and which do not: `ursus context --since HEAD --titles`
# Nodes

POL-BACKEND [policy]: Backend conventions for the sharing work (constrains SHARE)
MANAGE-01 [behavior]: Owner shares an item by email (in SHARE-MANAGE, depends_on DM-SHARE)
MAIL-01 [behavior]: First share emails the recipient (in SHARE-MAIL, depends_on MANAGE-02, depends_on POL-NAMES)
APP [feature]: Item management application (no links)
HISTORY [feature]: What happened to an item (in APP)
NAMES [feature]: How people are named to each other (in APP)
POL-NAMES [policy]: Nobody's email address is shown to somebody else (constrains APP)
POL-NEW-API [policy]: New parts of the API cap lists at 100 and answer 201 on creation (constrains APP)
POL-HISTORY [policy]:
... [1431 more characters]
````
</details>

Now the code.


**13. Bash** 
````
cd /work/full-stack-fastapi-template; ursus link DEC-ACCESS constrains HIST-01; ursus link POL-BACKEND constrains HISTORY; ursus link POL-BACKEND constrains NAMES; ursus link HIST-01 implements DOM-ACCESS || true
cat > /tmp/edit.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) >= 1, (f, old)
    open(f, "w").write(s.replace(old, new, count))

m = "app/models.py"
sub(m, '''# Database model, database table inferred from class name
class User(''', '''FORMER_MEMBER = "Former member"


def display_name(user: User | None) -> str:
    """
    How a person is named to others. Never their email address.

    `None` stands for an account that no longer exists.
    """
    if user is None or not user.is_active:
        return FORMER_MEMBER
    if user.full_name and user.full_name.strip():
        return user.full_name.strip()
    return user.email.rsplit("@", 1)[0]


# Database model, database table inferred from class name
class User(''')
sub(m, '''cascade_delete=True)


# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''cascade_delete=True)

    @property
    def name(self) -> str:
        return display_name(self)


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    # None where showing it would give away somebody else's address
    email: EmailStr | None
    is_active: bool = True
    is_superuser: bool = False
    full_name: str | None = None
    name: str
    id: uuid.UUID
    created_at: datetime | None = None
''')
sub(m, '''# Generic message''', '''class ItemEventAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model, one row per entry of an item's history
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account of the person who acted is deleted
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemEventAction = Field(sa_type=String(18))
    at: datetime = Field(default_factory=get_datetime_utc)


# Properties to return via API, `by` is the person's name
class ItemEventPublic(SQLModel):
    action: ItemEventAction
    by: str
    at: datetime


class ItemEventsPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Generic message''')

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update", "from sqlmodel import Session, col, delete, select")
sub(c, '''    ItemCreate,
    ItemShare,''', '''    ItemCreate,
    ItemEvent,
    ItemEventAction,
    ItemShare,''')
sub(c, '''    ItemShare,
    SharePermission,''', '''    ItemShare,
    ItemUpdate,
    SharePermission,''')

... [10635 more characters]
````
<details><summary>result, 3248 chars</summary>

````
linked
linked
linked
linked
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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/aafea0927c06_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: aafea0927c06
Revises: c7da77eb8a43
Create Date: 2026-12-25 02:28:25.525558

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'aafea0927c06'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=18), nullable=False),
    sa.Column('at', sqlmodel.s
... [748 more characters]
````
</details>

Next the migration cleanup and the tests.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=$(ls app/alembic/versions/*itemevent*.py); python - "$f" <<'EOF'
import sys; f=sys.argv[1]; s=open(f).read()
s=s.replace("import sqlmodel.sql.sqltypes\n","").replace("sqlmodel.sql.sqltypes.UTCDateTime()","sa.DateTime(timezone=True)")
s=s.replace("    # ### commands auto generated by Alembic - please adjust! ###\n","").replace("    # ### end Alembic commands ###\n","")
open(f,"w").write(s)
EOF
alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -1

cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from threading import Barrier

from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlalchemy import inspect
from sqlmodel import Session, col, select

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.main import app
from app.models import (
    Item,
    ItemEvent,
    ItemEventAction,
    SharePermission,
    User,
    UserCreate,
    get_datetime_utc,
)
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email
from tests.utils.utils import random_email, random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


def make_user(
    db: Session,
    *,
    full_name: str | None = None,
    is_superuser: bool = False,
    email: str | None = None,
) -> User:
    user_in = UserCreate(
        email=email or random_email(),
        password=random_lower_string(),
        full_name=full_name,
        is_superuser=is_superuser,
    )
    return crud.create_user(session=db, user_create=user_in)


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def make_item(db: Session) -> tuple[Item, User]:
    item = create_random_item(db)
    return item, db.get_one(User, item.owner_id)


def entries(db: Session, item_id: uuid.UUID) -> list[tuple[str, uuid.UUID | None]]:
    """Oldest first."""
    db.expire_all()
    statement = (
        select(ItemEvent)
        .where(ItemEvent.item_id == item_id)
        .order_by(col(ItemEvent.at))
    )
    return [(e.action, e.actor_id) for e in db.exec(statement).all()]


def history(
    client: TestClient, item_id: uuid.UUID, headers: dict[str, str], query: str = ""
) -> dict:  # type: ignore[type-arg]
    response = client.get(f"{ITEMS}/{item_id}/history{query}", headers=headers)
    assert response.status_code == 200
    return response.json()  # type: ignore[no-any-return]


def share(
    client: TestClient,
    item_id: uuid.UUID,
    headers: dict[str, str],
    user: User,
    permission: str,
) -> None:
    response = client.post(
        f"{ITEMS}/{item_id}/shares",
        headers=headers,
        json={"email": user.email, "permission": permission},
  
... [18213 more characters]
````
<details><summary>result, 1980 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> aafea0927c06, Add itemevent table
No new upgrade operations detected.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_history.py: 8 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_history.py: 8 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_history.py::test_migration - AssertionError
1 failed, 122 passed, 161 warnings in 25.50s
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q tests/api/routes/test_item_history.py -k migration -p no:warnings 2>&1 | grep -v Warn | grep -n 'assert\|Error\|upgrade\|downgrade' | head -30; cat app/alembic/env.py | head -40; alembic current 2>&1 | tail -1
````
<details><summary>result, 1874 chars</summary>

````
16:>           command.downgrade(config, "c7da77eb8a43")
20:../.venv/lib/python3.14/site-packages/alembic/command.py:534: in downgrade
48:>   assert config.config_file_name is not None
50:E   AssertionError
52:app/alembic/env.py:13: AssertionError
67:            command.downgrade(config, "c7da77eb8a43")
68:            assert "itemevent" not in inspect(engine).get_table_names()
69:            command.upgrade(config, "head")
70:            command.downgrade(config, "c7da77eb8a43")
72:>           command.upgrade(config, "head")
76:../.venv/lib/python3.14/site-packages/alembic/command.py:487: in upgrade
104:>   assert config.config_file_name is not None
106:E   AssertionError
108:app/alembic/env.py:13: AssertionError
110:FAILED tests/api/routes/test_item_history.py::test_migration - AssertionError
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
aafea0927c06 (head)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
f="tests/api/routes/test_item_history.py"; s=open(f).read()
i=s.index("    config = Config()"); j=s.index('    assert "itemevent" in inspect(engine)')
s=s[:i]+'''    def alembic(*args: str) -> None:
        # A process of its own: env.py reconfigures logging
        subprocess.run([sys.executable, "-m", "alembic", *args], cwd=BACKEND, check=True)

    try:
        alembic("downgrade", "c7da77eb8a43")
        assert "itemevent" not in inspect(engine).get_table_names()
        alembic("upgrade", "head")
        alembic("downgrade", "c7da77eb8a43")
    finally:
        alembic("upgrade", "head")
'''+s[j:]
s=s.replace("import uuid\n","import subprocess\nimport sys\nimport uuid\n").replace("from alembic import command\nfrom alembic.config import Config\n","")
s=s.replace('ITEMS = f"{API}/items"\n','ITEMS = f"{API}/items"\nBACKEND = Path(__file__).parents[3]\n')
open(f,"w").write(s)
EOF
ruff check app tests/api/routes/test_item_history.py tests/api/routes/test_names.py tests/api/routes/test_new_api_rules.py; ruff format app tests; git status --short; pytest -q -p no:warnings 2>&1 | tail -3; mypy app; ty check app; ruff check app; ruff format app --check; alembic current 2>&1 | tail -1
````
<details><summary>result, 1499 chars</summary>

````
All checks passed!
2 files reformatted, 38 files left unchanged
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/behaviors/MANAGE-01.json
 M ../specgraph/nodes/decisions/DEC-ACCESS.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/aafea0927c06_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? tests/api/routes/test_new_api_rules.py
?? ../specgraph/nodes/behaviors/HIST-01.json
?? ../specgraph/nodes/behaviors/HIST-02.json
?? ../specgraph/nodes/behaviors/HIST-03.json
?? ../specgraph/nodes/behaviors/HIST-04.json
?? ../specgraph/nodes/behaviors/NAME-01.json
?? ../specgraph/nodes/data-models/DM-EVENT.json
?? ../specgraph/nodes/features/APP.json
?? ../specgraph/nodes/features/HISTORY.json
?? ../specgraph/nodes/features/NAMES.json
?? ../specgraph/nodes/policies/POL-HISTORY.json
?? ../specgraph/nodes/policies/POL-NAMES.json
?? ../specgraph/nodes/policies/POL-NEW-API.json
........................................................................ [ 58%]
...................................................                      [100%]
123 passed in 35.01s
Success: no issues found in 20 source files
All checks passed!
All checks passed!
20 files already formatted
aafea0927c06 (head)
````
</details>

All 123 tests, mypy, ty and ruff pass. Now I'll break each stated property on purpose and confirm a test notices.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/mut.py <<'EOF'
import subprocess
I="app/api/routes/items.py"; C="app/crud.py"; U="app/api/routes/users.py"; M="app/models.py"; S="app/api/routes/item_shares.py"
muts=[
 (I,"le=100","le=101"), (I,"skip: Annotated[int, Query(ge=0)]","skip: Annotated[int, Query()]"),
 (I,"col(ItemEvent.at).desc()","col(ItemEvent.at).asc()"), (I,".offset(skip)\n        .limit(limit)\n    )\n    events",".limit(limit)\n    )\n    events"),
 (I,"select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)","select(func.count()).select_from(ItemEvent)"),
 (I,".where(ItemEvent.item_id == id)\n        .order_by",".order_by"),
 (I,"    if not crud.get_item_access(session=session, user=current_user, item=item):\n        raise","    if False:\n        raise"),
 (C,"if getattr(db_item, key) != value","if True"),
 (C,"if share.permission != permission:","if True:"),
 (C,".with_for_update()\n        .execution_options",".execution_options"),
 (C,"    if session.exec(statement).first() is None:\n        return False","    session.exec(statement)"),
 (C,"        action=ItemEventAction.created,","        action=ItemEventAction.changed,"),
 (C,".where(col(ItemShare.user_id) == db_user.id)\n",".where(col(ItemShare.user_id) == None)\n"),
 (M,"if user is None or not user.is_active:","if user is None:"),
 (M,"user.full_name and user.full_name.strip()","user.full_name"),
 (U,"if user.id != viewer.id and sent_email is None:","if False:"),
 (U,"if user.id != viewer.id and sent_email is None:","if sent_email is None:"),
 (U,"return to_public(user, current_user)","return user"),
 (U,"sent_email=user_in.email","sent_email=None"),
 (S,"shared_by = current_user.name","shared_by = current_user.email"),
 (M,'ondelete="SET NULL"','ondelete="CASCADE"'),
]
for f,a,b in muts:
    s=open(f).read(); assert a in s,(f,a)
    if f==M and "SET NULL" in a:
        continue
    open(f,"w").write(s.replace(a,b,1))
    try:
        r=subprocess.run(["pytest","-q","-x","-p","no:warnings","tests"],capture_output=True,text=True,timeout=200)
        print("CAUGHT" if r.returncode else "MISSED", f, repr(a[:60]), r.stdout.strip().splitlines()[-1][:110])
    finally:
        open(f,"w").write(s)
EOF
python /tmp/mut.py; git diff --stat; pytest -q -p no:warnings 2>&1 | tail -1
````
<details><summary>result, 2748 chars</summary>

````
CAUGHT app/api/routes/items.py 'le=100' 1 failed, 5 passed in 6.86s
CAUGHT app/api/routes/items.py 'skip: Annotated[int, Query(ge=0)]' 1 failed, 5 passed in 7.11s
CAUGHT app/api/routes/items.py 'col(ItemEvent.at).desc()' 1 failed, 3 passed in 5.67s
CAUGHT app/api/routes/items.py '.offset(skip)\n        .limit(limit)\n    )\n    events' 1 failed, 5 passed in 5.42s
CAUGHT app/api/routes/items.py 'select(func.count()).select_from(ItemEvent).where(ItemEvent.' 1 failed, 5 passed in 6.36s
CAUGHT app/api/routes/items.py '.where(ItemEvent.item_id == id)\n        .order_by' 1 failed, 5 passed in 5.80s
CAUGHT app/api/routes/items.py '    if not crud.get_item_access(session=session, user=curren' 1 failed, 5 passed in 6.13s
CAUGHT app/crud.py 'if getattr(db_item, key) != value' 1 failed in 1.29s
CAUGHT app/crud.py 'if share.permission != permission:' 1 failed, 1 passed in 3.56s
CAUGHT app/crud.py '.with_for_update()\n        .execution_options' 1 failed, 2 passed in 3.36s
CAUGHT app/crud.py '    if session.exec(statement).first() is None:\n        retu' 1 failed, 1 passed in 2.60s
CAUGHT app/crud.py '        action=ItemEventAction.created,' 1 failed in 0.94s
CAUGHT app/crud.py '.where(col(ItemShare.user_id) == db_user.id)\n' 1 failed, 3 passed in 4.63s
CAUGHT app/models.py 'if user is None or not user.is_active:' 1 failed, 6 passed in 8.13s
CAUGHT app/models.py 'user.full_name and user.full_name.strip()' 1 failed, 6 passed in 10.22s
CAUGHT app/api/routes/users.py 'if user.id != viewer.id and sent_email is None:' 1 failed, 80 passed in 47.16s
CAUGHT app/api/routes/users.py 'if user.id != viewer.id and sent_email is None:' 1 failed, 80 passed in 46.17s
CAUGHT app/api/routes/users.py 'return to_public(user, current_user)' 1 failed, 80 passed in 47.58s
CAUGHT app/api/routes/users.py 'sent_email=user_in.email' 1 failed, 80 passed in 34.22s
CAUGHT app/api/routes/item_shares.py 'shared_by = current_user.name' 1 failed, 30 passed in 25.76s
 backend/app/api/routes/item_shares.py        |  13 ++-
 backend/app/api/routes/items.py              |  59 +++++++++---
 backend/app/api/routes/users.py              |  28 ++++--
 backend/app/crud.py                          | 136 +++++++++++++++++++++++++--
 backend/app/models.py                        |  60 +++++++++++-
 backend/tests/api/routes/test_item_shares.py |   4 +-
 backend/tests/api/routes/test_users.py       |   3 +-
 specgraph/graph.json                         |  61 ++++++++++++
 specgraph/nodes/behaviors/MAIL-01.json       
... [248 more characters]
````
</details>

Every deliberate break was caught. Last step: run the graph's checks, write the work log and commit.


**18. Bash** 
````
cd /work/full-stack-fastapi-template; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **minor** Tried: give `crud.set_item_share` a required `actor_id` so no change can be recorded without a person. Happened: an existing test calls it without one, and POL-BACKEND wants existing tests unchanged. Did: made it optional; without it the entry is still recorded and reads "Former member".
- **major** Tried: keep "existing tests keep passing unchanged" (POL-BACKEND) while hiding addresses as requested. Happened: existing tests assert that a superuser reads another user's email and that the share mail contains the sharer's address. Did: followed the request, changed those assertions, amended POL-BACKEND.
- **major** Guessed: "never show anybody's email address" also covers the superuser user administration, which the frontend's admin page relies on. Did: applied it; consequence recorded in the commit message.
- **minor** Tried: run the migration test through `alembic.command` with an in-memory config. Happened: `app/alembic/env.py` asserts a config file and reconfigures logging. Did: the test runs `python -m alembic` as a subprocess.
EOF
ursus context --since HEAD --checks | grep -E '^(cd|pytest)' | sort -u > /tmp/checks.txt; wc -l /tmp/checks.txt; while read -r c; do out=$(bash -c "$c -q -p no:warnings" 2>&1); echo "$? $(echo "$out"|tail -1) :: ${c:0:150}"; done < /tmp/checks.txt; ursus check --strict; ursus fmt --check && echo fmt ok; ursus affected --since HEAD | head -20; ls .git/hooks | grep -v sample
````
<details><summary>result, 3226 chars</summary>

````
11 /tmp/checks.txt
0 ======================= 10 passed, 20 warnings in 13.19s ======================= :: cd backend && pytest tests/api/routes/test_item_history.py  # POL-HISTORY
0 ================= 2 passed, 8 deselected, 9 warnings in 1.26s ================== :: cd backend && pytest tests/api/routes/test_item_history.py -k account_deletion  # HIST-04
0 ================= 1 passed, 9 deselected, 8 warnings in 0.91s ================== :: cd backend && pytest tests/api/routes/test_item_history.py -k create_and_change  # HIST-02
4 ERROR: file or directory not found: or :: cd backend && pytest tests/api/routes/test_item_history.py -k migration or goes_with_item or names_people  # DM-EVENT
4 ERROR: file or directory not found: or :: cd backend && pytest tests/api/routes/test_item_history.py -k read or names_people  # HIST-01
4 ERROR: file or directory not found: or :: cd backend && pytest tests/api/routes/test_item_history.py -k share_events or concurrent  # HIST-03
0 ======================== 7 passed, 19 warnings in 2.82s ======================== :: cd backend && pytest tests/api/routes/test_item_shares.py::test_create_share tests/api/routes/test_item_shares.py::test_create_share_as_superuser test
0 ======================== 3 passed, 10 warnings in 1.39s ======================== :: cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_
0 ======================== 8 passed, 10 warnings in 2.03s ======================== :: cd backend && pytest tests/api/routes/test_names.py  # NAME-01
0 ======================== 9 passed, 12 warnings in 2.50s ======================== :: cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py::test_history_names_people  # POL-NAMES
0 ======================== 2 passed, 4 warnings in 0.20s ========================= :: cd backend && pytest tests/api/routes/test_new_api_rules.py  # POL-NEW-API
ok: 0 error(s), 0 warning(s)
fmt ok
Changed: POL-BACKEND, MANAGE-01, MAIL-01, APP, HISTORY, NAMES, POL-NAMES, POL-NEW-API, POL-HISTORY, DM-EVENT, HIST-01, HIST-02, HIST-03, HIST-04, NAME-01
Changed, but not in what they say: DEC-ACCESS

Not edited, but built on a change. Read each one:
MAIL-02	A mail problem never fails sharing	via MANAGE-01
MANAGE-02	Sharing again changes the permission	via MANAGE-01
MANAGE-03	Sharing with the owner or an unknown person is refused	via MANAGE-01
MANAGE-04	List an item's shares	via MANA
... [726 more characters]
````
</details>

Three graph check commands lost their quotes when I created them. Fixing that and rerunning.


**19. Bash** 
````
cd /work/full-stack-fastapi-template
ursus edit DM-EVENT --replace "-k migration or goes_with_item or names_people" "-k 'migration or goes_with_item or names_people'"
ursus edit HIST-01 --replace "-k read or names_people" "-k 'read or names_people'"
ursus edit HIST-03 --replace "-k share_events or concurrent" "-k 'share_events or concurrent'"
ursus context --since HEAD --checks | grep -E '^cd.* -k ' | sort -u > /tmp/checks.txt; while read -r c; do out=$(bash -c "${c%%  #*} -q -p no:warnings" 2>&1); echo "$? $(echo "$out"|tail -1) :: $c"; done < /tmp/checks.txt
ursus check --strict
echo '- **minor** Tried: build `--verification` commands with a shell helper. Happened: the quotes around `-k` expressions were lost and `ursus check --strict` still passed; found only by running the commands. Did: fixed with `ursus edit`.' >> /work/handoff/worklog.md
git add -A backend specgraph && git status --short | grep -v '^[AM] ' ; git commit -q -F - <<'EOF'
Add item history, stop showing email addresses to others

- GET /api/v1/items/{id}/history, backed by a new itemevent table.
- Creating, changing, sharing, permission changes and unsharing are
  recorded, including shares ended by deleting an account.
- People are named by full name, the part of the address before the @, or
  "Former member"; other people's addresses are no longer returned or mailed.
- Graph rules for the whole product: addresses, history completeness, and
  limit <= 100 / 201 for new parts of the API.

The frontend is unchanged. Its admin page now shows no address for other
users, and its Edit User form will not save until an address is typed in,
which replaces the user's address if it differs.

Open decisions:
- Superusers no longer see others' addresses in /users answers (email is null); alternative: exempt user administration (POL-NAMES, NAME-01).
- An answer may repeat an address sent in the same request, e.g. POST shares; alternative: null there too (POL-NAMES).
- /users answers gain `name`; full_name stays the stored value, also for deactivated users; alternative: overwrite full_name (NAME-01).
- Deleting an account records `unshared` on items shared with it, by whoever deleted it (HIST-04).
- Deactivation and superuser status changes are not item history (POL-HISTORY).
- History does not say whom a share was with; alternative: an extra field (HIST-01).
- history limit defaults to 100; negative skip or limit is 422 (HIST-01).
- POL-BACKEND was "Existing tests keep passing unchanged."; now adds "except where a requirement takes away the behaviour they assert." Reason: two share mail tests and one superuser user test asserted addresses (POL-BACKEND).
EOF
ursus sync --code backend/app backend/tests; git status --short; git log --oneline | head -2
````
<details><summary>result, 867 chars</summary>

````
edited
edited
edited
0 3 passed, 7 deselected in 8.52s :: cd backend && pytest tests/api/routes/test_item_history.py -k 'migration or goes_with_item or names_people'  # DM-EVENT
0 2 passed, 8 deselected in 3.46s :: cd backend && pytest tests/api/routes/test_item_history.py -k 'read or names_people'  # HIST-01
0 2 passed, 8 deselected in 1.94s :: cd backend && pytest tests/api/routes/test_item_history.py -k 'share_events or concurrent'  # HIST-03
0 2 passed, 8 deselected in 2.01s :: cd backend && pytest tests/api/routes/test_item_history.py -k account_deletion  # HIST-04
0 1 passed, 9 deselected in 0.85s :: cd backend && pytest tests/api/routes/test_item_history.py -k create_and_change  # HIST-02
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
5c0b676 Add item history, stop showing email addresses to others
afd9227 Initial commit
````
</details>

I added `GET /api/v1/items/{id}/history` and stopped other people's email addresses being returned or mailed. It's all in one commit (`5c0b676`).

**Check before shipping: the admin page**

I applied "never show anybody's email address" to superusers too, and didn't touch the frontend. So on the admin page:
- The email column is blank for everyone except yourself.
- **Edit User won't save until an address is typed in.** A different address replaces the user's real one.
- Users without a full name show as "N/A", because the page doesn't yet use the new `name` field.

If you meant user administration to be exempt, that is a small change. Otherwise the frontend needs updating before this goes out.

**What's built**
- **History:** creating, changing, sharing, permission changes and unsharing are recorded, together with the change itself. Unchanged saves aren't.
- **Names:** people appear as their full name, else the part before the `@`, else "Former member". This covers the history, user answers and the share mail.
- **Your two API rules:** history refuses `limit` above 100. Both rules are in the spec graph for the whole product.

**Decided for you**
- Deleting an account ends its shares, so each affected item records `unshared`.
- Deactivating an account or changing superuser status isn't recorded, as neither is done to an item.
- A response may repeat an address you sent in that same request, such as when creating a share.
- User responses gain `name`, and `email` is `null` for other people. `full_name` stays as stored, even for deactivated accounts, so admins can still edit it.
- History entries don't say whom a share was with, since you listed only `action`, `by` and `at`.
- Some existing tests expected addresses to be visible. I updated them, and relaxed the graph rule that said existing tests must stay unchanged.

**Checks**
- `pytest`: 123 passed.
- `mypy app`, `ty check app`, `ruff check app` and `ruff format app --check`: clean.
- `alembic check`: no differences between models and migrations.
- `ursus check --strict` and `ursus sync`: ok.
- I deliberately broke the main behaviours one at a time, and a test failed each time.

**Not covered by tests**
- The row lock that keeps two simultaneous edits of an item from being misrecorded.
- The "201 on creation" test has nothing to check yet, as this change adds no new creation endpoint.

The work log is in `/work/handoff/worklog.md`.
