# 3 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph specgraph/nodes .claude/skills backend backend/app backend/app/* /work/handoff; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md
````
<details><summary>result, 7423 chars</summary>

````
c2d03d0 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py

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
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests

backend/app:
.
..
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

backend/app/alembic:
.
..
README
env.py
script.py.mako
versions

backend/app/api:
.
..
__init__.py
deps.py
main.py
routes

backend/app/core:
.
..
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
.
..
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
.
..
index.html

specgraph:
.
..
graph.json
nodes

specgraph/nodes:
.
..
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
2. **Context.** `ursus context ID...` with all nodes of the task in one call, those you just wrote included. It prints what they say and everything that binds 
... [4923 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; cat .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs; ursus --help
````
<details><summary>result, 10944 chars</summary>

````
---
name: ursus-author
description: Add, edit, remove or rename nodes and edges of a spec graph (graph.json + nodes/) with the ursus CLI. Use when asked to specify a behavior, decision, policy or feature, link nodes, change a node's text, drop or rename a node, or supersede a decision.
---

# Author a spec graph

The graph is found from the current directory upwards; `-g PATH` names another one. Rules and fields: docs `node-types.md`, `edge-types.md`, `minimalism.md`; every command: `cli.md`.

0. **No graph yet?** `ursus init ID --title T --description D` starts `specgraph/` with its first feature. That feature is the graph's `root`: the product itself. Below it a feature per user-visible capability (`--parent`), scaffolding as a foundation.
    - **A rule for the whole product** `constrains` the root and thereby every feature in it, those added later too; do not link it to each feature. A narrower rule constrains the feature or layer it covers.
    - A graph without a root: create the product feature, let it contain the features, and run `ursus root ID`. It points out what the feature does not contain, as `ursus new` and `ursus lint` do from then on.
1. **Look first.** `ursus context --outline` lists what the product has and the rules that bind it; then `ursus search TERM...` and `ursus show ID`. Edit an existing node when one already covers the fact; add a node only when it removes an ambiguity (minimalism (docs `minimalism.md`)).
2. **Create.** `ursus new TYPE ID --title T ...` with the required flags of the type (listed at the end of `ursus new --help`). `--parent P` puts it into a feature, `--link EDGE:TARGET` and `--constraint RULE` (both repeatable) save editing it afterwards; TARGET may be a node that you create next. For example:

    ```bash
    ursus new behavior CART-03 --parent CART --title "An empty cart cannot be ordered" \
      --expectation "When somebody orders with an empty cart, the answer is 400 and no order exists." \
      --constraint "A cart with only sold out goods counts as empty." --link depends_on:CART-01 \
      --verification "pytest tests/test_cart.py -k empty" --assert "400 and no order" --assert "sold out goods do not count"
    ```

    Invalid input writes nothing (exit 2); read the violations and rerun.
3. **Verification is real.** Write a `verification` that fails when the behavior is broken or gone: a targeted test that asserts the outcome, not a grep, a file-exists check or a test filter that selects no test (docs `
... [8444 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; cat /opt/ursus/docs/workflow.md
````
<details><summary>result, 16051 chars</summary>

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
... [13551 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context $(ursus context --outline | grep -oE '^\s*[A-Z][A-Z0-9-]+ \[(behavior|data_model|domain|decision|policy)\]' | awk '{print $1}')
````
<details><summary>result, 14444 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.

Rules: POL-BACKEND, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE

# DATA-02 [behavior]: Shares disappear with the item or either account

When an item, its owner's account or a recipient's account is deleted, every share involved is gone and the deletion itself succeeds.
- Covers all existing delete paths: DELETE /items/{id}, DELETE /users/me and DELETE /users/{user_id}. A recipient's deletion leaves the item itself in place.
- Deactivating an account (is_active=false) removes nothing.

Rules: POL-BACKEND, DOM-ACCESS
In: SHARE-DATA
Depends on: DM-SHARE

# DM-SHARE [data_model]: ItemShare table

New table model `ItemShare(SQLModel, table=True)` (table `itemshare`) in app/models.py: item_id UUID (FK item.id, ondelete CASCADE, primary key); user_id UUID (FK user.id, ondelete CASCADE, primary key, indexed); permission `SharePermission` (StrEnum: view, edit) stored as `sa_type=String(4)`, not null; created_at declared like Item.created_at (timezone aware), not null. At most one share per (item, user). The item's owner never has a share. Shares exist only as rows here.
- Define no ORM Relationship between ItemShare and Item or User: rows are removed by the database cascades. (A relationship without passive_deletes would make SQLAlchemy try to null the primary-key columns when an item or user is deleted.)
- The row does not record who created the share; `either person` in the request means the item's owner and the recipient.

Rules: POL-BACKEND, DOM-ACCESS
In: SHARE-DATA

# ITEM-01 [behavior]: Shared users can read the item

When a user holding a view or edit share calls GET /items/{id}, they get 200 with the item; a user with no access still gets 403.

Rules: POL-BACKEND, DOM-ACCESS, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-02 [behavior]: Edit permission allows changing the item

When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.
- The owner_id of the item does not change.

Rules: POL-BACKEND, DOM-ACCESS,
... [11944 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/deps.py app/api/main.py app/utils.py
````
<details><summary>result, 16610 chars</summary>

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
... [14110 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/{items,item_shares,users,private,login}.py app/email-templates/item_shared.html; ls app/api/routes app/alembic/versions tests tests/* 
````
<details><summary>result, 27964 chars</summary>

````
import uuid
from typing import Any, Literal

from fastapi import APIRouter, HTTPException
from sqlalchemy import ColumnElement
from sqlmodel import col, exists, func, or_, select

from app import crud
from app.api.deps import CurrentUser, SessionDep
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemPublic,
    ItemShare,
    ItemsPublic,
    ItemUpdate,
    Message,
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
    # An item whose share was removed since the page was read is dropped
    items_public = [
        to_public(item, accesses[item.id]) for item in items if item.id in accesses
    ]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    access = crud.get_item_access(session=session, user=current_user, item=item)
    if not access
... [25464 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_users.py tests/conftest.py tests/utils/*.py; ls tests/api/routes tests/scripts; grep -n "email" tests/api/routes/test_private.py tests/api/routes/test_item_shares.py | head -60; grep -rn "email\|full_name" ../frontend/src --include=*.tsx -l | grep -v client
````
<details><summary>result, 26109 chars</summary>

````
import uuid
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.core.security import verify_password
from app.models import User, UserCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_email, random_lower_string


def test_get_users_superuser_me(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    r = client.get(f"{settings.API_V1_STR}/users/me", headers=superuser_token_headers)
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["is_superuser"]
    assert current_user["email"] == settings.FIRST_SUPERUSER


def test_get_users_normal_user_me(
    client: TestClient, normal_user_token_headers: dict[str, str]
) -> None:
    r = client.get(f"{settings.API_V1_STR}/users/me", headers=normal_user_token_headers)
    current_user = r.json()
    assert current_user
    assert current_user["is_active"] is True
    assert current_user["is_superuser"] is False
    assert current_user["email"] == settings.EMAIL_TEST_USER


def test_create_user_new_email(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
) -> None:
    with (
        patch("app.utils.send_email", return_value=None),
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.SMTP_USER", "admin@example.com"),
    ):
        username = random_email()
        password = random_lower_string()
        data = {"email": username, "password": password}
        r = client.post(
            f"{settings.API_V1_STR}/users/",
            headers=superuser_token_headers,
            json=data,
        )
        assert 200 <= r.status_code < 300
        created_user = r.json()
        user = crud.get_user_by_email(session=db, email=username)
        assert user
        assert user.email == created_user["email"]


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
    assert 200 <= r.
... [23609 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; grep -n "" ../specgraph/graph.json | head -60; cat ../specgraph/nodes/behaviors/MAIL-01.json; ls tests/api/routes; sed -n 1,60p tests/api/routes/test_item_shares.py; grep -n "def test_\|migrat\|alembic" tests/api/routes/test_item_shares.py tests/scripts/*.py | head -80; cat scripts/test.sh scripts/lint.sh ../.pre-commit-config.yaml
````
<details><summary>result, 10781 chars</summary>

````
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
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('user_id', sa.Uuid(), nullable=False),
    sa.Column('permission', sa.String(length=4), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), nullable=False),
    sa.ForeignKeyConstraint(['item_id'], ['item.id'], ondelete='CASCADE'),
    sa.ForeignKeyConstraint(['user_id'], ['user.id'], ondelete='CASCADE'),
    sa.PrimaryKeyConstraint('item_id', 'user_id')
    )
    op.create_index(op.f('ix_itemshare_user_id'), 'itemshare', ['user_id'], unique=False)


def downgrade():
    op.drop_index(op.f('ix_itemshare_user_id'), table_name='itemshare')
    op.drop_table('itemshare')
1:{
2:  "specgraphVersion": "1.0.0",
3:  "nodes": [
4:    {
5:      "id": "SHARE",
6:      "path": "nodes/features/SHARE.json",
7:      "expectedType": "feature"
8:    },
9:    {
10:      "id": "SHARE-DATA",
11:      "path": "nodes/features/SHARE-DATA.json",
12:      "expectedType": "feature"
13:    },
14:    {
15:      "id": "SHARE-ITEMS",
16:      "path": "nodes/features/SHARE-ITEMS.json",
17:      "expectedType": "feature"
18:    },
19:    {
20:      "id": "SHARE-MANAGE",
21:      "path": "nodes/features/SHARE-MANAGE.json",
22:      "expectedType": "feature"
23:    },
24:    {
25:      "id": "SHARE-MAIL",
26:      "path": "nodes/features/SHARE-MAIL.json",
27:      "expectedType": "feature"
28:    },
29:    {
30:      "id": "POL-BACKEND",
31:      "path": "nodes/policies/POL-BACKEND.json",
32:      "expectedType": "policy"
33:    },
34:    {
35:      "id": "DOM-ACCESS",
36:      "path": "nodes/domain/DOM-ACCESS.json",
37:      "expectedType": "domain"
38:    },
39:    {
40:      "id": "DEC-ACCESS",
41:      "path": "nodes/decisions/DEC-ACCESS.json",
42:      "expectedType": "decision"
43:    },
44:    {
45:      "id": "DM-SHARE",
46:      "path": "nodes/data-models/DM-SHARE.json",
47:      "expectedType": "data_model"
48:    },
49:    {
50:      "id": "DATA-01",
51:      "path": "nodes/behaviors/DATA-01.json",
52:      "expectedType": "behavior"
53:    },
54:    {
55:      "id": "DATA-02",
56:      "path": "nodes/behaviors/DATA-02.json",
57:      "expectedTy
... [8281 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; cat components/Admin/EditUser.tsx | sed -n 40,130p; cat components/Admin/columns.tsx; grep -rn "email" routes/_layout/index.tsx components/Sidebar/User.tsx
````
<details><summary>result, 5481 chars</summary>

````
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
      full_name: user.full_name ?? undefined,
      is_superuser: user.is_superuser,
      is_active: user.is_active,
    },
  })

  const mutation = useMutation({
    mutationFn: (data: FormData) =>
      UsersService.updateUser({ path: { user_id: user.id }, body: data }),
    onSuccess: () => {
      showSuccessToast("User updated successfully")
      setIsOpen(false)
      onSuccess()
    },
    onError: handleError.bind(showErrorToast),
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["users"] })
    },
  })

  const onSubmit = (data: FormData) => {
    // exclude confirm_password from submission data and remove password if empty
    const { confirm_password: _, ...submitData } = data
    if (!submitData.password) {
      delete submitData.password
    }
    mutation.mutate(submitData)
  }

  return (
    <Dialog open={isOpen} onOpenChange={setIsOpen}>
      <DropdownMenuItem
        onSelect={(e) => e.preventDefault()}
        onClick={() => setIsOpen(true)}
      >
        <Pencil />
        Edit User
      </DropdownMenuItem>
      <DialogContent className="sm:max-w-md">
        <Form {...form}>
          <form onSubmit={form.handleSubmit(onSubmit)}>
            <DialogHeader>
              <DialogTitle>Edit User</DialogTitle>
              <DialogDescription>
                Update the user details below.
              </DialogDescription>
            </DialogHeader>
            <div className="grid gap-4 py-4">
              <FormField
                control={form.control}
                name="email"
                render={({ field }) => (
    
... [2981 more characters]
````
</details>

Checked the existing code, tests and frontend. Now settling the design (history events, and where emails currently leak, including the superuser user endpoints) before writing the spec nodes.


**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 91,216p tests/api/routes/test_item_shares.py; sed -n 312,362p tests/api/routes/test_item_shares.py; sed -n 414,500p tests/api/routes/test_item_shares.py; ls ../.git/hooks | grep -v sample; grep -rn "create_item\|set_item_share\|ItemShare\b" app tests --include=*.py | grep -v "^app/models.py"
````
<details><summary>result, 11616 chars</summary>

````
def test_create_share(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, owner),
        json=share_body(recipient, "edit"),
    )
    assert response.status_code == 200
    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"


def test_create_share_as_superuser(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    item, _ = make_item(db)
    recipient = make_user(db)
    response = client.post(
        shares_url(item), headers=superuser_token_headers, json=share_body(recipient)
    )
    assert response.status_code == 200

    superuser = make_user(db, is_superuser=True)
    response = client.post(
        shares_url(item),
        headers=headers_for(client, db, superuser),
        json=share_body(superuser),
    )
    assert response.status_code == 200
    assert shares_of(db, item) == {recipient.id: "view", superuser.id: "view"}


@pytest.mark.parametrize(
    "body",
    [
        {"email": "a@example.com", "permission": "owner"},
        {"email": "not-an-email", "permission": "view"},
        {
            "email": f"{'a' * 64}@{'b' * 63}.{'c' * 63}.{'d' * 63}.com",
            "permission": "view",
        },
        {"email": "a@example.com"},
        {"permission": "view"},
    ],
)
def test_create_share_invalid_body(
    client: TestClient, db: Session, body: dict[str, str]
) -> None:
    item, owner = make_item(db)
    response = client.post(
        shares_url(item), headers=headers_for(client, db, owner), json=body
    )
    assert response.status_code == 422
    assert shares_of(db, item) == {}


def test_create_share_again_updates_permission(client: TestClient, db: Session) -> None:
    item, owner = make_item(db)
    recipient = make_user(db)
    headers = headers_for(client, db, owner)
    for permission in ("view", "edit", "edit"):
        response = client.post(
            shares_url(item),
            headers=headers,
            json=share_body(recipient, permission),
        )
        assert response.status_code ==
... [9116 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ursus new --help | tail -25; ursus edit --help; ursus link --help; ursus show SHARE; cat specgraph/nodes/policies/POL-BACKEND.json specgraph/nodes/behaviors/DATA-02.json
````
<details><summary>result, 6566 chars</summary>

````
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
      --link <EDGE:TARGET>           A link of the new node (repeatable), e.g. `--link depends_on:OTHER`. OTHER may be created later
  -h, --help                         Print help

Required besides --title, by type:
  feature, layer   --description
  behavior         --expectation --verification
  decision         --statement --category --verification --rationale
  policy           --statement --severity --verification
  domain, foundation, design_token, ui_contract, api_contract, data_model, equivalence_contract, pipeline
                   --statement --verification
  artifact         cannot be made here: it needs an `artifact` field, so write its file and index entry
Change what a node says, without touching its file: validated before writing. For links: `link`, `unlink`

Usage: ursus edit [OPTIONS] <--title <TITLE>|--text <TEXT>|--replace <OLD> <NEW>|--constraint <RULE>|--drop-constraint <TEXT>|--verification <COMMAND>|--assert <PROPERTY>|--drop-verification <TEXT>|--drop-assert <TEXT>|--category <CATEGORY>|--severity <SEVERITY>|--rationale <RATIONALE>> <ID>

Arguments:
  <ID>  

Options:
  -g, --graph <GRAPH>             Directory holding graph.json, or a repo root holding specgraph/. Default: found from the current directory upwards, up to the repository root
      --title <TITLE>             
      --text <TEXT>               The new expectation, statement or description, whichever the node has. `-` reads it from stdin
      --replace <OLD> <NEW>       Replace a passage that stands exactly once in the title, text, constraints, checks, asserts and rationale 
... [4066 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template
set -e
ursus new feature APP --title "Items application" --description "Users keep items and share them. What binds this feature binds everything the application does, now and later."
ursus link APP contains SHARE
ursus root APP
ursus new feature HISTORY --parent APP --title "Item history" --description "What happened to an item, and who did it."
ursus new feature NAMES --parent APP --title "How people are named" --description "What one person sees of another."

ursus new policy POL-API --severity hard --title "Rules for new parts of the API" \
 --statement "Every part of the API added from now on: a list gives at most 100 entries at a time and refuses a limit above 100 with 422; where something new is created, the answer is 201. The addresses that existed before the item history stay as they are (their limits and status codes included), because the frontend depends on them." \
 --verification "cd backend && pytest tests/api/routes/test_item_history.py -k paging" --assert "history: limit 100 accepted, 101 refused with 422" \
 --link constrains:APP

ursus new policy POL-PRIVACY --severity hard --title "Nobody sees another person's email address" \
 --statement "Nobody is ever shown somebody else's email address, by the API or by a mail, whoever is looking (superusers included). The one exception is the list of an item's shares (GET /items/{id}/shares), where the owner typed it in. Everywhere else a person appears by name: the full name; without a (non-blank) full name, the part of the address before the @; and Former member when the account is deactivated or deleted. This binds everything added later." \
 --verification "cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py" --assert "no response or mail shows another person's address outside the share list" --assert "full name, else local part, else Former member" \
 --link constrains:APP

ursus new policy POL-HISTORY --severity hard --title "An item's history is complete" \
 --statement "Everything people do to an item or to who can reach it is recorded in the item's history, no matter who does it, superusers included, so that owners can settle arguments with it: whatever can be done to an item is found there. This includes every way added later, and what happens to access as a side effect of another act (deleting an account ends its shares). A request that changes nothing is not an event." \
 --verification "cd backend && pytest tests/api/routes/test_item_history.py" --assert "every way of changing an item or its shares leaves an entry, superuser acts included" --assert "requests that change nothing leave none" \
 --link constrains:APP

ursus new data_model DM-EVENT --parent HISTORY --title "ItemEvent table" \
 --statement "Table model ItemEvent (table itemevent): id UUID primary key; item_id (FK item.id, ondelete CASCADE, indexed); actor_id (FK user.id, ondelete SET NULL, nullable, ind
... [5645 more characters]
````
<details><summary>result, 2122 chars</summary>

````
created nodes/features/APP.json
linked
APP is now the root
created nodes/features/HISTORY.json
created nodes/features/NAMES.json
created nodes/policies/POL-API.json
created nodes/policies/POL-PRIVACY.json
created nodes/policies/POL-HISTORY.json
created nodes/data-models/DM-EVENT.json
created nodes/behaviors/HIST-01.json
created nodes/behaviors/HIST-02.json
created nodes/behaviors/HIST-03.json
created nodes/behaviors/NAME-01.json
edited
edited
edited
edited
ok: 0 error(s), 0 warning(s)
Changed: POL-BACKEND, DM-SHARE, DATA-02, MAIL-01, APP, HISTORY, NAMES, POL-API, POL-PRIVACY, POL-HISTORY, DM-EVENT, HIST-01, HIST-02, HIST-03, NAME-01

Not edited, but built on a change. Read each one:
DATA-01	Migration adds the share table and is reversible	via DM-SHARE
ITEM-01	Shared users can read the item	via DM-SHARE
ITEM-02	Edit permission allows changing the item	via DM-SHARE
ITEM-03	Shared users cannot delete the item	via DM-SHARE
ITEM-04	Every returned item says what the caller may do	via DM-SHARE
ITEM-05	Listing without scope is unchanged	via DM-SHARE
ITEM-06	scope=shared lists items others shared with me	via DM-SHARE
ITEM-07	scope=all lists own and shared items together	via DM-SHARE
MANAGE-01	Owner shares an item by email	via DM-SHARE
MAIL-02	A mail problem never fails sharing	via DM-SHARE
MANAGE-02	Sharing again changes the permission	via DM-SHARE
MANAGE-03	Sharing with the owner or an unknown person is refused	via DM-SHARE
MANAGE-04	List an item's shares	via DM-SHARE
MANAGE-05	Owner ends a share	via DM-SHARE
MANAGE-06	Recipients can remove themselves	via DM-SHARE
MANAGE-07	Others cannot manage shares	via DM-SHARE

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
POL-BACKEND	Backend conventions for the sharing work	binds 21 nodes
POL-API	Rules for new parts of the API	binds 21 nodes
POL-PRIVACY	Nobody sees another person's email address	binds 21 nodes
POL-HISTORY	An item's history is complete	binds 21 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph passes `check --strict`. Now the code.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > /tmp/p.py <<'EOF'
import re
def sub(f, old, new, count=1):
    s = open(f).read()
    assert s.count(old) == count, (f, old, s.count(old))
    open(f, "w").write(s.replace(old, new))

m = "app/models.py"
sub(m, '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''', '''    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)

    @property
    def name(self) -> str:
        return person_name(self)


# The only way to name a person to somebody else: never by their address
def person_name(user: User | None) -> str:
    if user is None or not user.is_active:
        return "Former member"
    if user.full_name and user.full_name.strip():
        return user.full_name
    return user.email.partition("@")[0]
''')
sub(m, '''class UserPublic(UserBase):
    id: uuid.UUID
''', '''class UserPublic(UserBase):
    id: uuid.UUID
    # Empty when the caller may not see it (somebody else's address)
    email: str
    name: str
''')
sub(m, '''# Generic message
''', '''class ItemEventAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model, no ORM relationships: rows are removed by database cascades
class ItemEvent(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    actor_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemEventAction = Field(sa_type=String(20))
    at: datetime = Field(default_factory=get_datetime_utc, sa_type=DateTime(timezone=True))  # type: ignore


class ItemHistoryEntry(SQLModel):
    action: ItemEventAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemHistoryEntry]
    count: int


# Generic message
''')
sub(m, "from sqlmodel import Field,", "from sqlmodel import DateTime, Field,")

c = "app/crud.py"
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(c, '''    ItemCreate,
    ItemShare,
''', '''    ItemCreate,
    ItemEvent,
    ItemEventAction,
    ItemShare,
    ItemUpdate,
''')
sub(c, '''def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db_item = Item.model_validate(item_in, update={"owner_id": owner_id})
    session.add(db_item)
    session.commit()
''', '''def record_item_event(
    *,
    session: Session,
    item_id: uuid.UUID,
    actor_id: uuid.UUID | None,
    action: ItemEventAction,
) -> None:
    """
    Add an entry to the item's history; the caller commits it with the change.
    """
    session.add(ItemEvent(item_id=item_id, actor_id=actor_id, action=action))


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid
... [9989 more characters]
````
<details><summary>result, 5504 chars</summary>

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
INFO  [alembic.autogenerate.compare.tables] Detected added table 'itemevent'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_actor_id' on '('actor_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemevent_item_id' on '('item_id',)'
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/575ac9058169_add_itemevent_table.py ...  done
"""Add itemevent table

Revision ID: 575ac9058169
Revises: c7da77eb8a43
Create Date: 2026-12-24 17:09:11.722863

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '575ac9058169'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table('itemevent',
    sa.Column('id', sa.Uuid(), nullable=False),
    sa.Column('item_id', sa.Uuid(), nullable=False),
    sa.Column('actor_id', sa.Uuid(), nullable=True),
    sa.Column('action', sa.String(length=20), nullable=False),
    sa.Column('at', sa.DateTime(timezone=True), nullable=F
... [3004 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i '/^import sqlmodel.sql.sqltypes$/d' app/alembic/versions/575ac9058169_add_itemevent_table.py
grep -n "def test_migration" -B5 -A40 tests/api/routes/test_items_sharing.py
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend
grep -rn "alembic\|fe56" tests; ursus show DATA-01
````
<details><summary>result, 529 chars</summary>

````
# DATA-01 [behavior]: Migration adds the share table and is reversible

When a database at revision fe56fa70289e is upgraded to head the itemshare table is created, and downgrading to fe56fa70289e removes it again so that a second upgrade succeeds.
- One new Alembic revision in app/alembic/versions/ with down_revision 'fe56fa70289e'.
- The migration only creates and drops itemshare; existing tables and rows are not altered.
--- links out:
depends_on	DM-SHARE	ItemShare table
--- linked from:
contains	SHARE-DATA	Share storage
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat > tests/api/routes/test_item_history.py <<'EOF'
import uuid
from collections.abc import Generator
from datetime import datetime, timedelta
from pathlib import Path
from typing import Any
from unittest.mock import patch

import pytest
from alembic import command
from alembic.config import Config
from fastapi.testclient import TestClient
from sqlmodel import Session, col, func, select

from app.core.config import settings
from app.models import Item, ItemEvent, ItemEventAction, User, get_datetime_utc
from tests.utils.user import authentication_token_from_email, create_random_user
from tests.utils.utils import random_lower_string

API = settings.API_V1_STR
ITEMS = f"{API}/items"


@pytest.fixture(autouse=True)
def send_email() -> Generator[None]:
    with patch("app.api.routes.item_shares.send_email"):
        yield


def make_user(db: Session, full_name: str | None = None, **values: Any) -> User:
    user = create_random_user(db)
    user.sqlmodel_update({"full_name": full_name or random_lower_string(), **values})
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def create_item(client: TestClient, headers: dict[str, str]) -> str:
    response = client.post(f"{ITEMS}/", headers=headers, json={"title": "Tea"})
    assert response.status_code == 200
    return str(response.json()["id"])


def share(
    client: TestClient,
    headers: dict[str, str],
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


def history(
    client: TestClient, headers: dict[str, str], item_id: str
) -> list[tuple[str, str]]:
    response = client.get(f"{ITEMS}/{item_id}/history", headers=headers)
    assert response.status_code == 200
    return [(e["action"], e["by"]) for e in response.json()["data"]]


def events_of(db: Session, item_id: str) -> int:
    db.expire_all()
    statement = (
        select(func.count())
        .select_from(ItemEvent)
        .where(col(ItemEvent.item_id) == uuid.UUID(item_id))
    )
    return db.exec(statement).one()


def test_created_and_changed(client: TestClient, db: Session) -> None:
    owner, editor = make_user(db), make_user(db)
    boss = make_user(db, is_superuser=True)
    owner_headers = headers_for(client, db, owner)
    item_id = create_item(client, owner_headers)
    assert history(client, owner_headers, item_id) == [("created", owner.name)]

    share(client, owner_headers, item_id, editor, "edit")
    for user, body in (
        (owner, {"title": "Coffee"}),
        (editor, {"description": "Strong"}),
        (boss, {"description": None}),
    ):
        response = client
... [13287 more characters]
````
<details><summary>result, 1824 chars</summary>

````
app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

app/core/config.py:75
  /work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
    warnings.warn(message, stacklevel=1)

tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_items_sharing.py: 16 warnings
tests/api/routes/test_login.py: 6 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_history.py: 13 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 2 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
118 passed, 169 warnings in 26.99s
````
</details>

All 118 pass. I'll add concurrency tests for the two row locks (they stop one change being recorded twice), then run lint and type checks and break each property to confirm a test notices.


**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend
cat >> tests/api/routes/test_item_history.py <<'EOF'


def test_concurrent_share_changes_record_one_event(
    client: TestClient, db: Session
) -> None:
    owner, recipient = make_user(db), make_user(db)
    headers = headers_for(client, db, owner)
    item_id = create_item(client, headers)
    share(client, headers, item_id, recipient)
    ids = uuid.UUID(item_id), recipient.id

    def change() -> None:
        with Session(engine) as session:
            crud.set_item_share(
                session=session,
                item_id=ids[0],
                user_id=ids[1],
                permission=SharePermission.edit,
                actor_id=None,
            )

    run_together(change)
    assert events_of(db, item_id) == 3


def test_concurrent_equal_updates_record_one_event(
    client: TestClient, db: Session
) -> None:
    owner = make_user(db)
    headers = headers_for(client, db, owner)
    item_id = create_item(client, headers)

    def update() -> None:
        response = client.put(
            f"{ITEMS}/{item_id}", headers=headers, json={"title": "Coffee"}
        )
        assert response.status_code == 200

    run_together(update)
    assert events_of(db, item_id) == 2
EOF
python - <<'EOF'
f="tests/api/routes/test_item_history.py"
s=open(f).read()
s=s.replace("from collections.abc import Generator\n","from collections.abc import Callable, Generator\nfrom concurrent.futures import ThreadPoolExecutor\n")
s=s.replace("from pathlib import Path\n","from pathlib import Path\nfrom threading import Barrier\n")
s=s.replace("from app.core.config import settings\nfrom app.models import Item, ItemEvent, ItemEventAction, User, get_datetime_utc\n",
"""from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import (
    Item,
    ItemEvent,
    ItemEventAction,
    SharePermission,
    User,
    get_datetime_utc,
)
""")
s=s.replace('''def test_created_and_changed''','''def run_together(action: Callable[[], None], workers: int = 8) -> None:
    barrier = Barrier(workers)

    def start(_: int) -> None:
        barrier.wait()
        action()

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(start, range(workers)))


def test_created_and_changed''')
open(f,"w").write(s)
EOF
ruff format app tests; ruff check app tests; mypy app; ty check app; pytest -q -p no:warnings 2>&1 | tail -3
git status --short
cat > /tmp/mut.py <<'EOF'
import subprocess
muts = [
 ("app/api/routes/items.py","Query(ge=0, le=100)] = 100","Query(ge=0, le=1000)] = 100"),
 ("app/api/routes/items.py","col(ItemEvent.at).desc()","col(ItemEvent.at).asc()"),
 ("app/api/routes/items.py","        .where(ItemEvent.item_id == id)\n        .order_by","        .order_by"),
 ("app/api/routes/items.py","select(func.count()).select_from(ItemEvent).where(ItemEvent.item_id == id)","select(func.count()).select_from(ItemEvent)"),
 ("app/api/routes/items.py","    if not cr
... [1921 more characters]
````
<details><summary>result, 4677 chars</summary>

````
1 file reformatted, 38 files left unchanged
All checks passed!
app/models.py:187: error: Unused "type: ignore" comment  [unused-ignore]
Found 1 error in 1 file (checked 20 source files)
warning[unused-type-ignore-comment]: Unused blanket `type: ignore` directive
   --> app/models.py:187:8
    |
187 |     )  # type: ignore
    |        ^^^^^^^^^^^^^^
help: Remove the unused suppression comment
    |
186 |         default_factory=get_datetime_utc, sa_type=DateTime(timezone=True)
    -     )  # type: ignore
187 +     )
188 |
    |

Found 1 diagnostic
........................................................................ [ 60%]
................................................                         [100%]
120 passed in 35.88s
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/behaviors/DATA-02.json
 M ../specgraph/nodes/behaviors/MAIL-01.json
 M ../specgraph/nodes/data-models/DM-SHARE.json
 M ../specgraph/nodes/policies/POL-BACKEND.json
?? app/alembic/versions/575ac9058169_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
?? ../specgraph/nodes/behaviors/HIST-01.json
?? ../specgraph/nodes/behaviors/HIST-02.json
?? ../specgraph/nodes/behaviors/HIST-03.json
?? ../specgraph/nodes/behaviors/NAME-01.json
?? ../specgraph/nodes/data-models/DM-EVENT.json
?? ../specgraph/nodes/features/APP.json
?? ../specgraph/nodes/features/HISTORY.json
?? ../specgraph/nodes/features/NAMES.json
?? ../specgraph/nodes/policies/POL-API.json
?? ../specgraph/nodes/policies/POL-HISTORY.json
?? ../specgraph/nodes/policies/POL-PRIVACY.json
caught app/api/routes/items.py 'Query(ge=0, le=100)] = 100' 1 failed, 8 passed in 8.16s
caught app/api/routes/items.py 'col(ItemEvent.at).desc()' 1 failed in 2.20s
caught app/api/routes/items.py '        .where(ItemEvent.item_id == id)\n        .order_by' 1 failed, 2 passed in 3.34s
caught app/api/routes/items.py 'select(func.count()).select_from(ItemEvent).where(ItemEvent.' 1 failed, 6 passed in 7.21s
caught app/api/routes/items.py '    if not crud.get_item_access(session=session, user=curren' 1 failed, 6 passed in 7.32s
caught app/api/routes/items.py 'item = session.get(Item, id, with_for_update=True)' 1 failed, 13 passed in 10.77s
caught app/crud.py 'if getattr(db_item, key) != value' 1 failed, 1 passed in 2.38s
caugh
... [2177 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend
sed -i 's/sa_type=DateTime(timezone=True))  # type: ignore/sa_type=DateTime(timezone=True))/; ' app/models.py
python - <<'EOF'
f="app/models.py"
s=open(f).read().replace("default_factory=get_datetime_utc, sa_type=DateTime(timezone=True)\n    )  # type: ignore","default_factory=get_datetime_utc, sa_type=DateTime(timezone=True)\n    )")
open(f,"w").write(s)
f="tests/api/routes/test_item_history.py"
s=open(f).read()
s=s.replace("from threading import Barrier\n","from threading import Barrier\nfrom time import sleep\n")
s=s.replace("    Item,\n    ItemEvent,\n    ItemEventAction,\n","    Item,\n    ItemEvent,\n    ItemEventAction,\n    ItemShare,\n")
s+='''

def run_while_uncommitted(other: Session, action: Callable[[], None]) -> None:
    """Start `action` while `other` has an open transaction, then commit that."""
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(action)
        sleep(1)  # long enough for the action to reach the other's lock
        other.commit()
        future.result(timeout=10)


def test_permission_set_meanwhile_is_not_recorded_again(
    client: TestClient, db: Session
) -> None:
    owner, recipient = make_user(db), make_user(db)
    headers = headers_for(client, db, owner)
    item_id = create_item(client, headers)
    share(client, headers, item_id, recipient)
    ids = uuid.UUID(item_id), recipient.id

    def change() -> None:
        with Session(engine) as session:
            crud.set_item_share(
                session=session,
                item_id=ids[0],
                user_id=ids[1],
                permission=SharePermission.edit,
            )

    with Session(engine) as other:
        row = other.get(ItemShare, ids)
        assert row
        row.permission = SharePermission.edit
        other.add(row)
        other.flush()
        run_while_uncommitted(other, change)
    assert events_of(db, item_id) == 2


def test_share_made_during_account_deletion_is_recorded(
    client: TestClient, db: Session
) -> None:
    owner, leaver = make_user(db), make_user(db)
    headers = headers_for(client, db, owner)
    leaver_headers = headers_for(client, db, leaver)
    item_id = create_item(client, headers)

    def delete_account() -> None:
        response = client.delete(f"{API}/users/me", headers=leaver_headers)
        assert response.status_code == 200

    with Session(engine) as other:
        other.add(
            ItemShare(
                item_id=uuid.UUID(item_id),
                user_id=leaver.id,
                permission=SharePermission.view,
            )
        )
        other.flush()
        run_while_uncommitted(other, delete_account)
    assert history(client, headers, item_id)[0] == ("unshared", "Former member")
'''
open(f,"w").write(s)
EOF
cat > /tmp/mut2.py <<'EOF'
import subprocess
for f,o,n in [
 ("app/crud.py","col(ItemShare.permission)).where(*is_this_share).with_for_update()","col(ItemShare.permission)).where(*
... [799 more characters]
````
<details><summary>result, 1013 chars</summary>

````
caught col(ItemShare.permission)).where(*is_this_share).w ['tests/api/routes/test_item_history.py:369: AssertionError', '=========================== short test summary info ============================', 'FAILED tests/api/routes/test_item_history.py::test_concurrent_share_changes_record_one_event', '1 failed, 15 passed in 18.81s']
caught select(User.id).where(User.id == db_user.id).with_ ['tests/api/routes/test_item_history.py:448: AssertionError', '=========================== short test summary info ============================', 'FAILED tests/api/routes/test_item_history.py::test_share_made_during_account_deletion_is_recorded', '1 failed, 15 passed in 15.43s']
39 files left unchanged
All checks passed!
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 59%]
..................................................                       [100%]
122 passed in 42.64s
No new upgrade operations detected.
575ac9058169 (head)
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend
python - <<'EOF'
f="tests/api/routes/test_item_history.py"
s=open(f).read()
old='''        row = other.get(ItemShare, ids)
        assert row
        row.permission = SharePermission.edit
        other.add(row)
        other.flush()
        run_while_uncommitted(other, change)
'''
new='''        # Locked but not yet changed: the insert does not wait for this, the
        # comparison has to
        row = other.get(ItemShare, ids, with_for_update=True)
        assert row

        def set_edit() -> None:
            row.permission = SharePermission.edit
            other.add(row)

        run_while_uncommitted(other, change, before_commit=set_edit)
'''
assert s.count(old)==1
s=s.replace(old,new)
old='''def run_while_uncommitted(other: Session, action: Callable[[], None]) -> None:'''
new='''def run_while_uncommitted(
    other: Session,
    action: Callable[[], None],
    before_commit: Callable[[], None] = lambda: None,
) -> None:'''
s=s.replace(old,new).replace("        other.commit()\n        future.result","        before_commit()\n        other.commit()\n        future.result")
open(f,"w").write(s)
EOF
python - <<'EOF'
import subprocess
f="app/crud.py"; o="col(ItemShare.permission)).where(*is_this_share).with_for_update()"
s=open(f).read(); open(f,"w").write(s.replace(o,"col(ItemShare.permission)).where(*is_this_share)"))
try:
    r=subprocess.run("pytest -q -p no:warnings tests/api/routes/test_item_history.py -k meanwhile",shell=True,capture_output=True,text=True,timeout=120)
    print(r.returncode, r.stdout.strip().splitlines()[-1])
finally: open(f,"w").write(s)
EOF
ruff format app tests; ruff check app tests; mypy app; ty check app; pytest -q -p no:warnings 2>&1 | tail -3; git diff --stat app/crud.py
cd ..; ursus context HIST-01 HIST-02 HIST-03 NAME-01 DM-EVENT MAIL-01 --checks
````
<details><summary>result, 2951 chars</summary>

````
1 1 failed, 15 deselected in 1.97s
39 files left unchanged
All checks passed!
Success: no issues found in 20 source files
All checks passed!
........................................................................ [ 59%]
..................................................                       [100%]
122 passed in 47.72s
 backend/app/crud.py | 137 +++++++++++++++++++++++++++++++++++++++++++++++-----
 1 file changed, 126 insertions(+), 11 deletions(-)
cd backend && pytest tests/api/routes/test_item_history.py -k 'read or paging or names'
  for HIST-01
  - owner, view and edit recipients and superusers get 200; a stranger 403; unknown item 404
  - newest first, only this item's events, count ignores skip and limit
  - by is full name, local part or Former member
  - limit 101 is 422, 100 is accepted, negative refused
cd backend && pytest tests/api/routes/test_item_history.py -k 'created or changed or migration'
  for HIST-02
  - created once, by the creator
  - changed by owner, edit recipient and superuser
  - same values or an empty body add nothing, a refused update neither
  - items from before the migration have no history
cd backend && pytest tests/api/routes/test_item_history.py -k 'share or account'
  for HIST-03
  - shared, permission_changed, unshared by owner, superuser and self-removing recipient
  - same permission and refused requests add nothing
  - both account deletions record unshared on the items concerned
cd backend && pytest tests/api/routes/test_names.py
  for NAME-01
  - other users have empty email and a name in list, read and update
  - own entry keeps the email
  - deactivated users are Former member with null full_name
cd backend && alembic check && pytest tests/api/routes/test_item_history.py -k 'deleted or migration'
  for DM-EVENT
  - schema matches the models
  - history rows vanish with the item, also when the owner's account is deleted
cd backend && pytest tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only tests/api/routes/test_item_shares.py::test_share_email_escapes_html
  for MAIL-01
  - one call to the recipient, title and sharer in subject and html
  - none after a permission change
  - a title and full_name containing <b> and & appear escaped in html
cd backend && pytest tests/api/routes/test_item_history.py -k paging
  for POL-API
cd backend && pytest tests/api/routes/test_names.py tests/api/routes/test_item_history.py tests/api/routes/test_item_shares.py
  for POL-PRIVACY
cd backend && pyte
... [451 more characters]
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template
sed -i 's/def test_permission_set_meanwhile_is_not_recorded_again/def test_share_permission_set_meanwhile_is_not_recorded_again/; s/def test_concurrent_equal_updates_record_one_event/def test_concurrent_equal_changes_record_one_event/' backend/tests/api/routes/test_item_history.py
ursus link DOM-ACCESS constrains HISTORY; ursus link DEC-ACCESS constrains HISTORY; ursus link POL-BACKEND constrains HISTORY; ursus link POL-BACKEND constrains NAMES
ursus edit POL-BACKEND --replace "Scope is backend only:" "Scope is backend only (backend/):"
grep -n "shared_by\|sharedBy\|@" packages/react-email/emails/item_shared.tsx
cd backend; ruff format app tests; ruff check app tests
for k in 'read or paging or names' 'created or changed or migration' 'share or account' 'deleted or migration'; do pytest -q -p no:warnings tests/api/routes/test_item_history.py -k "$k" 2>&1 | tail -1; done
pytest -q -p no:warnings 2>&1 | tail -1; mypy app && ty check app && ruff format app --check && alembic check 2>&1 | tail -1; cd ..; ursus check --strict; ursus fmt --check; echo $?; ursus lint | head -20
cat > /work/handoff/worklog.md <<'EOF'
# Work log

- [major, guessed] "Never show anybody's email" vs. the superuser user endpoints (GET /users/, GET/PATCH /users/{id}), which the frontend admin pages use. Wanted: the owner's word on whether admins are meant. Followed the request literally: `email` is "" for others, new `name` field. The frontend's Edit User form requires a valid email, so it now cannot be saved for another user without typing one; frontend/ is out of scope.
- [minor] POL-BACKEND says "Existing tests keep passing unchanged", but three existing tests asserted addresses that the request forbids. Changed those three and narrowed the rule by one clause.
- [minor] The graph had no root, so there was nowhere to put rules for the whole product. Created feature APP and made it the root.
- [minor] `ursus context --checks` prints some verifications as raw JSON ({"command":..,"cwd":..}) and others as ready commands. Wanted: one form. Read the JSON by hand.
- [minor] My first lock test did not exercise the lock (the ON CONFLICT insert already waits for an open update); noticed by removing the lock, rewrote the test.
EOF
git status --short | wc -l
````
<details><summary>result, 613 chars</summary>

````
linked
linked
linked
linked
edited
1:import { Text } from "@react-email/components"
11:  shared_by: string
18:  shared_by = "{{ shared_by }}",
34:        <Detail label="Shared by" value={shared_by} />
39 files left unchanged
All checks passed!
3 passed, 13 deselected in 3.45s
3 passed, 13 deselected in 2.55s
7 passed, 9 deselected in 8.49s
3 passed, 13 deselected in 1.57s
122 passed in 46.10s
Success: no issues found in 20 source files
All checks passed!
20 files already formatted
No new upgrade operations detected.
ok: 0 error(s), 0 warning(s)
0
0 finding(s)
root: APP
components: 1 (largest 39 node(s))
28
````
</details>

**21. Bash** 
````
cd /work/full-stack-fastapi-template
git add -A && git commit -q -F - <<'EOF'
Add item history and stop showing other people's addresses

GET /items/{id}/history lists who created, changed, shared, re-permissioned
and unshared an item. People are named by full name, local part of the
address, or "Former member"; nobody else's address is returned or mailed,
except in an item's share list.

Spec: new root APP with rules POL-API, POL-PRIVACY, POL-HISTORY, features
HISTORY (DM-EVENT, HIST-01..03) and NAMES (NAME-01); MAIL-01 updated.

Open decisions:
- Superuser user endpoints return email "" for others and a new `name`; alternative: treat admin user management as exempt (NAME-01). The frontend's Edit User form requires an email and needs a follow-up.
- full_name is null for a deactivated other user and otherwise stored as is; alternative: put the fallback name there, which saving the form would persist (NAME-01).
- A reply may repeat the address its own request sent; alternative: blank it too (NAME-01).
- Deleting an account records `unshared` for its shares (HIST-03).
- Deactivation and superuser changes are not item events; alternative: record them on every item concerned (HIST-03).
- History shows people's names as they are now (HIST-01).
- POL-BACKEND: "Existing tests keep passing unchanged." -> "Existing tests keep passing unchanged, except where they assert behaviour that a later request changed."; three tests asserted addresses the request forbids.
EOF
ursus sync --code backend/app backend/tests; git status --short; git log --stat --oneline -1 | tail -3
````
<details><summary>result, 220 chars</summary>

````
ok: 0 of 1 change(s) break the spec/code rule
 specgraph/nodes/policies/POL-HISTORY.json          |  22 +
 specgraph/nodes/policies/POL-PRIVACY.json          |  22 +
 28 files changed, 1134 insertions(+), 49 deletions(-)
````
</details>

I added the item history and stopped the API and mails from showing other people's addresses, apart from the cases listed below, all in one commit. **The admin's "Edit User" form in the frontend needs a follow-up before this ships.**

**The frontend problem**
Superusers no longer see other people's addresses in the user list or user details. `email` now comes back as an empty string for anyone but yourself, and there is a new `name` field. The form requires a valid email, so an admin can't save another user (to reactivate them, say) without typing one in. The admin table also shows a blank email column and doesn't display `name` yet. I didn't touch `frontend/`, since the project's backend rules forbid it.

**What I built**
- `GET /api/v1/items/{id}/history`, newest first, with `action`, `by` and `at`. A `limit` above 100 is refused with 422.
- A new `itemevent` table and its migration. Existing items start with an empty history.
- Names everywhere outside the share list follow your rule, including the share mail.
- The spec graph now has a product-level root, with your rules for new API parts, addresses and complete history bound to everything under it.

**What I decided for you**
- **Admins:** I read "never show anybody's email address" as covering superusers too.
- **Echoes:** a reply may repeat an address the same request just sent (creating a user, creating a share, the admin's password-recovery preview).
- **Account deletion:** it records `unshared` on each item the account had access to.
- **Not recorded:** deactivating an account or changing superuser rights, because these act on the account rather than on an item. If owners should see them in disputes, that's a change to make.
- **Names in history:** they are shown as they are now, not as they were at the time. Deactivated people also get `full_name: null` in admin views.
- **Existing tests:** three asserted the old behaviour (addresses in admin replies and the share mail). I changed them and amended the rule that said existing tests stay unchanged.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 122 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check`, `ruff format --check` | clean |
| `alembic check` | no pending changes |
| `ursus check --strict`, `ursus sync` | ok |

I also broke the key rules in the code one at a time to confirm a test notices. The one that no test caught is an extra database flush during account deletion, which is only a safeguard.

The work log is in `/work/handoff/worklog.md`.
