# 2 / s4


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls -a . specgraph backend backend/app backend/app/* backend/tests .claude/skills; cat CLAUDE.md AGENTS.md 2>/dev/null; cat .claude/skills/ursus-implement/SKILL.md .claude/skills/ursus-author/SKILL.md; ls /opt/ursus/docs
````
<details><summary>result, 14591 chars</summary>

````
9a3c9c4 Add comments on items and a setting to switch mails off
b4a019e Add archiving of items
e030e6a Add item history, hide others' email addresses
24a5362 Initial commit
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
node_modules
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
item_comment.html
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
.
..
index.html

backend/tests:
.
..
__init__.py
api
conftest.py
crud
scripts
utils

specgraph:
.
..
graph.json
nodes
---
name: ursus-implement
description: Change code in a repository that has a spec graph (graph.json + nodes/). Use when asked to build, fix or change something there, also when the request names no node, or to implement a behavior or "the next node".
---

# Implement from the spec

Workflow background: docs `workflow.md`; constraint semantics: `constraints.md`.

1. **Find the nodes of the task, before any code.** `ursus context --outline` shows what the product has and the rules that bind it; `ursus search TERM...` finds text.
    - The task names nodes, or existing ones cover it: take those. "The next node" is a behavior whose `depends_on` targets are done.
    - The task is a request for something new or different: write it into the graph first, with skill `ursus-author`: new nodes, and existing ones changed where the request changes them. Code written first and described afterwards has been built witho
... [12091 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline; ursus lint 2>&1 | tail -20
````
<details><summary>result, 12470 chars</summary>

````
# Nodes

APP [feature]: Items app backend API
  ARCHIVE [feature]: Put items away
    ARCH-01 [behavior]: Migration adds archived_at and is reversible
    ARCH-02 [behavior]: Archive and restore an item
    ARCH-03 [behavior]: Ask for the archive
    DM-ARCHIVE [data_model]: Item.archived_at
  COMMENTS [feature]: Comments on items
    CMT-01 [behavior]: Migration adds comments and the mail setting
    CMT-02 [behavior]: List an item's comments
    CMT-03 [behavior]: Add a comment
    CMT-04 [behavior]: Remove a comment
    CMT-05 [behavior]: A comment emails the owner and earlier commenters
    DEC-COMMENT-ACCESS [decision]: Comment routes decide from membership, not from item access
    DM-COMMENT [data_model]: ItemComment table
  HISTORY [feature]: What happened to an item
    DM-EVENT [data_model]: ItemEvent table
    HIST-01 [behavior]: Migration adds the history table, empty, and is reversible
    HIST-02 [behavior]: Read an item's history
    HIST-03 [behavior]: Creating and changing an item is recorded
    HIST-04 [behavior]: Sharing and unsharing are recorded
    HIST-05 [behavior]: Deleting an account records the shares it ends
  NOTIFY [feature]: Mail settings
    NOTIFY-01 [behavior]: People switch their mails off and on
    NOTIFY-02 [behavior]: The test mail respects the setting
  PEOPLE [feature]: How people are named to each other
    NAME-01 [behavior]: User endpoints hide other people's addresses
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
      ITEM-05 [behavior]: Listing without scope lists one's own items
      ITEM-06 [behavior]: scope=shared lists items others shared with me
      ITEM-07 [behavior]: scope=all lists own and shared items together
    SHARE-MAIL [feature]: Share notification email
      MAIL-01 [behavior]: First share emails the recipient
      MAIL-02 [behavior]: A mail problem never fails sharing
    SHARE-MANAGE [feature]: Share management endpoints
      MANAGE-01 [beh
... [9970 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context ITEM-04 ITEM-05 ITEM-06 MANAGE-02 MANAGE-05 MANAGE-06 HIST-03 HIST-05 DATA-02 NOTIFY-01 NAME-01 MAIL-01 CMT-05 ARCH-02
````
<details><summary>result, 23648 chars</summary>

````
# ITEM-04 [behavior]: Every returned item says what the caller may do

Whenever the API returns an item (create, read one, update, archive, restore, list in any scope), it includes `access` = owner, edit or view for the calling user.
- `ItemPublic.access: ItemAccess` is required (no default). The routes return ORM objects today, so build responses with ItemPublic.model_validate(item, update={"access": ...}).
- For lists, load the caller's shares for the page in one query, not one query per item.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-05 [behavior]: Listing without scope lists one's own items

When GET /items/ is called without `scope`, a normal user gets only their own items (not shared ones), a superuser gets all items, in both cases leaving out archived ones, newest first, with skip (default 0), limit (default 100) and a count of the whole filtered set.
- Decision: ties in created_at are ordered by id desc (all scopes) so that pages are stable.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# ITEM-06 [behavior]: scope=shared lists items others shared with me

When GET /items/?scope=shared is called, `data` holds only items the caller has a share on and does not own, newest first, and `count` is the number of all such items regardless of skip and limit.
- `scope` is an optional query parameter typed Literal['shared','all'] | None; any other value is rejected with FastAPI's 422. Decision: there is no `own` value; omitting scope is the current behaviour.
- Decision: scope means the same for superusers as for everyone (only real shares count), and their access on these items is still `owner`.

Rules: the shared ones, DEC-ACCESS
In: SHARE-ITEMS
Depends on: DM-SHARE

# MANAGE-02 [behavior]: Sharing again changes the permission

When POST /items/{id}/shares names a user who already has a share on the item, that share's permission is set to the given value and returned with 200; no second share is created.
- Two simultaneous first shares must not produce a 500: insert with PostgreSQL ON CONFLICT DO NOTHING on (item_id, user_id) and update when nothing was inserted (or catch IntegrityError and update). Only the request that inserted counts as a first share. A core insert skips SQLModel default_factory, so pass created_at explicitly.

Rules: the shared ones, DEC-ACCESS
In: SHARE-MANAGE
Depends on: MANAGE-01

# MANAGE-05 [behavior]: Owner ends a share

When the owner or a superuser calls DELETE /i
... [21148 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat models.py crud.py utils.py
````
<details><summary>result, 27471 chars</summary>

````
import uuid
from datetime import UTC, datetime
from enum import StrEnum

from pydantic import EmailStr, field_validator
from sqlalchemy import true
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
    email_notifications: bool | None = None

    @field_validator("email_notifications")
    @classmethod
    def not_null(cls, value: bool | None) -> bool:
        # Only runs for a value that was sent: leaving it out is fine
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
    # Off: no mail except about the account itself
    email_notifications: bool = Field(
        default=True, sa_column_kwargs={"server_default": true()}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)


# Properties to return via API, id is always required.
# Build with crud.to_user_public: email is only set where the caller ma
... [24971 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/main.py api/deps.py api/routes/{items,item_shares,users,private,login,item_comments}.py; ls alembic/versions; cat email-templates/item_shared.html; ls ../tests/api/routes ../tests/utils ../tests/scripts; cat ../tests/conftest.py ../tests/utils/*.py ../pyproject.toml
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (47.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/55019233-71ad-4465-b7a6-f07c1426195b/tool-results/bsmb9ef67.txt

Preview (start and end):
from fastapi import APIRouter

from app.api.routes import (
    item_comments,
    item_shares,
    items,
    login,
    private,
    users,
    utils,
)
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)
api_router.include_router(item_shares.router)
api_router.include_router(item_comments.router)


[… 45.5KB omitted …]
    "sqlmodel>=0.0.46,<1.0.0",
    "pydantic-settings<3.0.0,>=2.2.1",
    "sentry-sdk[fastapi]>=2.70.0,<3.0.0",
    "pyjwt>=2.15.0,<3.0.0",
    "pwdlib[argon2,bcrypt]>=0.3.1",
]

[dependency-groups]
dev = [
    "pytest<10.0.0,>=7.4.3",
    "mypy<3.0.0,>=1.8.0",
    "ty>=0.0.25",
    "ruff<1.0.0,>=0.16.0",
    "coverage<8.0.0,>=7.4.3",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.mypy]
strict = true
exclude = ["venv", ".venv", "alembic"]

[tool.ruff]
target-version = "py314"
exclude = ["alembic"]

[tool.ruff.lint]
select = [
    "E",  # pycodestyle errors
    "W",  # pycodestyle warnings
    "F",  # pyflakes
    "I",  # isort
    "B",  # flake8-bugbear
    "C4",  # flake8-comprehensions
    "UP",  # pyupgrade
    "ARG001", # unused arguments in functions
    "T201",   # print statements are not allowed
]
ignore = [
    "E501",  # line too long, handled by black
    "B008",  # do not perform function calls in argument defaults
    "W191",  # indentation contains tabs
    "B904",  # Allow raising exceptions without from e, for HTTPException
]

[tool.ruff.lint.pyupgrade]
# Preserve types, even if a file imports `from __future__ import annotations`.
keep-runtime-typing = true

[tool.coverage.run]
source = ["app"]
dynamic_context = "test_function"

[tool.coverage.report]
show_missing = true
sort = "-Cover"

[tool.coverage.html]
show_contexts = true

[tool.ty.terminal]
error-on-warning = true

[tool.fastapi]
entrypoint = "app.main:app"
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/deps.py api/routes/items.py api/routes/item_shares.py
````
<details><summary>result, 14227 chars</summary>

````
from collections.abc import Generator
from typing import Annotated

import jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from pydantic import ValidationError
from sqlmodel import Session

from app.core import security
from app.core.config import settings
from app.core.db import engine
from app.models import TokenPayload, User

reusable_oauth2 = OAuth2PasswordBearer(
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
    ItemAction,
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
    current_user
... [11727 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/users.py api/routes/private.py
````
<details><summary>result, 8334 chars</summary>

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
    UserMe,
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

    users_public = [crud.to_user_public(user, viewer=current_user) for user in users]
    return UsersPublic(data=users_public, count=count)


@router.post(
    "/", dependencies=[Depends(get_current_active_superuser)], response_model=UserPublic
)
def create_user(
    *, session: SessionDep, current_user: CurrentUser, user_in: UserCreate
) -> Any:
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
    return crud.to_user_public(user, viewer=current_user, sent_email=user_in.email)


def to_user_me(user: User) -> UserMe:
    public = crud.to_user_public(user, viewer=user)
    return UserMe(**public.model_dump(), email_notifications=user.email_notifications)


@router.patch("/me", response
... [5834 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; ls alembic/versions ../tests/api/routes ../tests/utils ../tests/scripts; cat ../tests/conftest.py ../tests/utils/*.py; cat email-templates/item_comment.html; ls ../../packages/*/ ../../packages/react-email/emails; cat ../../packages/react-email/emails/item_comment.tsx ../../packages/react-email/package.json
````
<details><summary>result, 15405 chars</summary>

````
../tests/api/routes:
__init__.py
test_item_archive.py
test_item_comments.py
test_item_history.py
test_item_shares.py
test_items.py
test_items_sharing.py
test_login.py
test_names.py
test_notifications.py
test_private.py
test_users.py

../tests/scripts:
__init__.py
test_migration_comments.py

../tests/utils:
__init__.py
comment.py
item.py
user.py
utils.py

alembic/versions:
1a31ce608336_add_cascade_delete_relationships.py
79653d14f8fa_add_itemevent_table.py
7fafc0d648fd_add_archived_at_to_item.py
9c0a54914c78_add_max_length_for_string_varchar_.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fc86abd1b9e1_add_itemcomment_table_and_user_email_.py
fe56fa70289e_add_created_at_to_user_and_item.py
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
def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
    return authentication_token_from_email(
        client=client, email=settings.EMAIL_TEST_USER, db=db
    )
from dataclasses import dataclass

from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import Item, SharePermission, User
from tests.utils.item import create_random_item
from tests.utils.user import authentication_token_from_email, create_random_user

Headers = dict[str, str]


@dataclass
class Person:
    user: User
    headers: Headers


def create_person(
    client: TestClient, db: Session, full_name: str | Non
... [12905 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; ursus context --outline >/dev/null; for i in ITEM-02 CMT-01 NOTIFY-01 ARCH-01 NAME-01; do cat specgraph/nodes/$i.json; done; head -c 1500 specgraph/graph.json; ursus new --help | tail -30; which bun
````
<details><summary>result, 3512 chars</summary>

````
cat: specgraph/nodes/ITEM-02.json: No such file or directory
cat: specgraph/nodes/CMT-01.json: No such file or directory
cat: specgraph/nodes/NOTIFY-01.json: No such file or directory
cat: specgraph/nodes/ARCH-01.json: No such file or directory
cat: specgraph/nodes/NAME-01.json: No such file or directory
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
      "id": "ITEMUsage: ursus new [OPTIONS] --title <TITLE> <TY> <ID>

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
      --verification <VERIFICATION>  What to run to verify the node 
... [1012 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ls specgraph/nodes/*; cat specgraph/nodes/behaviors/{ITEM-02,NOTIFY-01,CMT-05}.json; cat /opt/ursus/docs/node-types.md | head -90; cat backend/tests/scripts/test_migration_comments.py; cat backend/app/alembic/versions/fc86*.py; cat packages/react-email/ui/Layout.tsx
````
<details><summary>result, 14774 chars</summary>

````
specgraph/nodes/behaviors:
ARCH-01.json
ARCH-02.json
ARCH-03.json
CMT-01.json
CMT-02.json
CMT-03.json
CMT-04.json
CMT-05.json
DATA-01.json
DATA-02.json
HIST-01.json
HIST-02.json
HIST-03.json
HIST-04.json
HIST-05.json
ITEM-01.json
ITEM-02.json
ITEM-03.json
ITEM-04.json
ITEM-05.json
ITEM-06.json
ITEM-07.json
MAIL-01.json
MAIL-02.json
MANAGE-01.json
MANAGE-02.json
MANAGE-03.json
MANAGE-04.json
MANAGE-05.json
MANAGE-06.json
MANAGE-07.json
NAME-01.json
NOTIFY-01.json
NOTIFY-02.json

specgraph/nodes/data-models:
DM-ARCHIVE.json
DM-COMMENT.json
DM-EVENT.json
DM-SHARE.json

specgraph/nodes/decisions:
DEC-ACCESS.json
DEC-COMMENT-ACCESS.json
DEC-MAIL.json

specgraph/nodes/domain:
DOM-ACCESS.json
DOM-ARCHIVE.json
DOM-HISTORY.json

specgraph/nodes/features:
APP.json
ARCHIVE.json
COMMENTS.json
HISTORY.json
NOTIFY.json
PEOPLE.json
SHARE-DATA.json
SHARE-ITEMS.json
SHARE-MAIL.json
SHARE-MANAGE.json
SHARE.json

specgraph/nodes/policies:
POL-BACKEND.json
POL-COMMENT-PRIVACY.json
POL-MAIL.json
POL-NAMES.json
POL-NEW-API.json
{
  "id": "ITEM-02",
  "type": "behavior",
  "title": "Edit permission allows changing the item",
  "expectation": "When a user holding an edit share calls PUT /items/{id}, the change is saved and returned with access `edit`; with a view share the call gets 403 and the item is unchanged.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_items_sharing.py::test_update_item_shared_edit tests/api/routes/test_items_sharing.py::test_update_item_shared_view_forbidden",
      "asserts": [
        "the second re-reads the row and finds title and description unchanged"
      ]
    }
  ],
  "constraints": [
    "The owner_id of the item does not change."
  ],
  "links": {
    "depends_on": [
      "DM-SHARE"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "NOTIFY-01",
  "type": "behavior",
  "title": "People switch their mails off and on",
  "expectation": "GET and PATCH /users/me answer with `email_notifications`, true for new accounts; PATCH /users/me with `email_notifications` changes it.",
  "constraints": [
    "null is 422; a PATCH without the field leaves it. Decision: only the person sees and changes it: it is in no other answer about accounts (response model UserMe) and not in the superuser's create or update requests."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_notifications.py -k setting",
      "asserts": [
        "new accounts h
... [12274 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/api/routes/test_item_comments.py | head -80; ursus context MANAGE-02 --checks | head -40; psql --version; python -c "import zoneinfo;z=zoneinfo.available_timezones();print(len(z),'localtime' in z,'Factory' in z)"; pip list 2>/dev/null | grep -i tzdata; cat backend/Dockerfile
````
<details><summary>result, 6026 chars</summary>

````
import uuid
from collections.abc import Generator
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app import crud
from app.core.config import settings
from app.models import ItemComment, SharePermission, User
from tests.utils.comment import (
    Headers,
    Person,
    SharedItem,
    create_person,
    create_shared_item,
)

SENTENCE = "You can switch these mails off in your settings."
FORBIDDEN = {"detail": "Not enough permissions"}


@pytest.fixture(autouse=True)
def send_email() -> Generator[MagicMock]:
    with (
        patch("app.api.routes.item_comments.send_email") as mock,
        patch("app.core.config.settings.SMTP_HOST", "localhost"),
        patch("app.core.config.settings.EMAILS_FROM_EMAIL", "info@example.com"),
    ):
        yield mock


@pytest.fixture
def shared(client: TestClient, db: Session) -> SharedItem:
    return create_shared_item(client, db)


def comment(
    client: TestClient, shared: SharedItem, person: Person, text: str = "Hello"
) -> str:
    r = client.post(
        f"{shared.url}/comments", headers=person.headers, json={"text": text}
    )
    assert r.status_code == 201, r.text
    return str(r.json()["id"])


def texts(client: TestClient, shared: SharedItem) -> list[str]:
    r = client.get(f"{shared.url}/comments", headers=shared.owner.headers)
    return [c["text"] for c in r.json()["data"]]


def actions(client: TestClient, shared: SharedItem, headers: Headers) -> list[str]:
    r = client.get(f"{shared.url}/history", headers=headers)
    assert r.json()["count"] == len(r.json()["data"])
    return [e["action"] for e in r.json()["data"]]


def recipients(send_email: MagicMock) -> list[str]:
    return sorted(c.kwargs["email_to"] for c in send_email.call_args_list)


def test_add_and_list_comments(
    client: TestClient, db: Session, shared: SharedItem
) -> None:
    people = [shared.owner, shared.viewer, shared.editor]
    answers = []
    for n, person in enumerate(people):
        r = client.post(
            f"{shared.url}/comments",
            headers=person.headers,
            json={"text": f"comment {n}"},
        )
        assert r.status_code == 201
        assert r.json()["mine"] is True
        answers.append(r.json())
    # A comment elsewhere must not show up
    other = create_shared_item(client, db)
    comment(client, other, other.owner, "elsewhere")
cd backend && pytest tests/api/routes/test_item_share
... [3526 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "update_item(\|ItemAction\.\|list(ItemAction" backend/app/api backend/tests | grep -v "action=ItemAction" | head -20; cat specgraph/nodes/{decisions/DEC-MAIL,domain/DOM-HISTORY,domain/DOM-ARCHIVE,data-models/DM-EVENT}.json specgraph/nodes/policies/POL-MAIL.json
````
<details><summary>result, 8686 chars</summary>

````
backend/app/api/routes/items.py:118:        comment_actions = [ItemAction.commented, ItemAction.comment_removed]
backend/app/api/routes/items.py:149:def update_item(
backend/app/api/routes/items.py:165:    item = crud.update_item(
backend/tests/api/routes/test_item_archive.py:305:    return crud.update_item(
backend/tests/api/routes/test_item_history.py:333:        crud.update_item(
backend/tests/api/routes/test_items.py:82:def test_update_item(
{
  "id": "DEC-MAIL",
  "type": "decision",
  "title": "Notification mails are sent in the background and may fail silently",
  "category": "pattern",
  "statement": "Notification mails (share, comment): after the change is committed, the POST route schedules the mail with FastAPI BackgroundTasks, only when settings.emails_enabled. The task gets plain strings (never the request session or ORM objects) and wraps both rendering and sending in try/except Exception that logs and swallows. Each route module imports send_email from app.utils by name, so tests patch `app.api.routes.item_shares.send_email` or `app.api.routes.item_comments.send_email`. Tests of sharing and commenting must patch send_email: the development .env points SMTP at localhost, so emails count as enabled.",
  "verification": [
    {
      "kind": "command",
      "command": "pytest tests/api/routes/test_item_shares.py::test_share_email_failure_does_not_fail_share",
      "cwd": "backend"
    }
  ],
  "metadata": {
    "rationale": "A slow or broken mail server must not delay or fail sharing; send_email asserts configuration and rendering can raise, so both are guarded.",
    "rejected_alternatives": [
      {
        "title": "Send inline like create_user does",
        "reason": "An exception or a slow SMTP server would fail or stall the share request."
      },
      {
        "title": "Task queue with retries",
        "reason": "No queue exists in the project and delivery guarantees were not requested."
      }
    ]
  },
  "links": {
    "constrains": [
      "SHARE-MAIL",
      "COMMENTS"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "DOM-HISTORY",
  "type": "domain",
  "title": "Item history is complete",
  "statement": "Whatever people do to an item, or to who can reach it, is recorded as an event of that item, no matter who does it, superusers included. Today these are: created, changed, shared, permission_changed, unshared, archived, restored, commented, comment_removed. Every operation added later th
... [6186 more characters]
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff; cd /work/full-stack-fastapi-template; cat > /tmp/mk.sh <<'EOF'
set -e
T='cd backend && pytest tests/api/routes/test_tasks.py'
ursus new feature TASKS --title "Who does what by when" --description "Items turn into tasks: someone is responsible for them, by a certain day. Backend only; all paths are below /api/v1." --parent APP
ursus new policy POL-DAYS --title "A day is the reader's day" --severity hard \
 --statement "Whenever we speak of a day (today, overdue, before or after a day, and whatever is added later), we mean the day where the person is who gets to see it: the calendar date at that moment in that account's time_zone, not the server's and not the UTC date. A stored date such as due_on is a plain calendar day: it is never shifted or converted, and reads the same for everyone." \
 --verification "$T -k 'overdue or day'" --assert "one instant makes the same due date overdue in Pacific/Auckland and not in Pacific/Honolulu" --assert "due_on is returned and mailed as stored" --link constrains:APP
ursus new data_model DM-TASK --title "Item assignee and due date, account time zone" --parent TASKS \
 --statement "Item has assignee_id (UUID, FK user.id, ondelete SET NULL, nullable, indexed) and due_on (date, nullable). User has time_zone (string of 64, not null, default \`UTC\`). ItemPublic has assignee_id, due_on and assignee_name (the assignee's crud.display_name, null when nobody is assigned). Item and User are linked by two foreign keys, so the User.items / Item.owner relationship names owner_id." \
 --verification "cd backend && alembic upgrade head && alembic check"
ursus new behavior TASK-01 --title "Migration adds assignee, due date and time zone" --parent TASKS --link depends_on:DM-TASK \
 --expectation "Upgrading from revision fc86abd1b9e1 adds item.assignee_id and item.due_on, NULL for existing items, and user.time_zone, UTC for existing accounts; downgrading removes them and a second upgrade succeeds." \
 --verification "cd backend && pytest tests/scripts/test_migration_tasks.py" --assert "existing items have no assignee and no due date, existing accounts UTC" --assert "downgrade removes the columns and upgrade succeeds again"
ursus new behavior TASK-02 --title "Set who is responsible for an item and by when" --parent TASKS --link depends_on:DM-TASK \
 --expectation "POST /items/ and PUT /items/{id} take assignee_id and due_on (a date); both are null at first, null clears them and leaving them out keeps them. Every returned item has assignee_id, assignee_name and due_on." \
 --constraint "An item can be assigned to its owner or to somebody who has it shared with edit. Anyone else (view share, no share, unknown id, a superuser who is neither) is 400 \`Assignee must be the owner or someone with edit access\`, and nothing of the request is saved. Creating an item, that is only the caller." \
 --constraint "Only owner access (owner and superusers) may change assignee_id or due_on (DOM-ACCESS): an edit share that s
... [7322 more characters]
````
<details><summary>result (error), 292 chars</summary>

````
Exit code 2
created nodes/features/TASKS.json
created nodes/policies/POL-DAYS.json
created nodes/data-models/DM-TASK.json
created nodes/behaviors/TASK-01.json
created nodes/behaviors/TASK-02.json
created nodes/behaviors/TASK-03.json
created nodes/behaviors/TASK-04.json
error: no node TASK-06
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'P'
s=open('/tmp/mk.sh').read()
head=s[:s.index('ursus new feature')]
a=s.index('ursus new behavior TASK-05'); b=s.index('ursus new behavior TASK-06'); c=s.index("\npython - <<'P'")
open('/tmp/mk2.sh','w').write(head+s[b:c]+'\n'+s[a:b]+s[c:])
P
bash /tmp/mk2.sh
cat >> /work/handoff/worklog.md <<'E'
- minor: `ursus new --link depends_on:X` refuses a node that is not created yet (my script created TASK-05 before TASK-06). Reordered.
E
````
<details><summary>result, 1103 chars</summary>

````
created nodes/behaviors/TASK-06.json
created nodes/behaviors/TASK-05.json
0 file(s) changed
ok: 0 error(s), 0 warning(s)
Changed: DEC-MAIL, DOM-HISTORY, DM-EVENT, DOM-ARCHIVE, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-06, TASK-05
Changed, but not in what they say: APP, POL-MAIL

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 11 nodes
DOM-HISTORY	Item history is complete	binds 48 nodes
DOM-ARCHIVE	Archived items are out of the way and frozen	binds 48 nodes
POL-DAYS	A day is the reader's day	binds 48 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
````
</details>

Graph is clean. Now the code.


**15. Bash** 
````
cd /work/full-stack-fastapi-template; cat specgraph/nodes/behaviors/HIST-0{2,4}.json
cat > /tmp/code.py <<'P'
def sub(p,a,b,c=1):
    s=open(p).read(); assert s.count(a)==c,(p,a,s.count(a)); open(p,'w').write(s.replace(a,b))
M='backend/app/models.py'
sub(M,"from datetime import UTC, datetime\n","from datetime import UTC, date, datetime\n")
sub(M,"from enum import StrEnum\n","from enum import StrEnum\nfrom zoneinfo import available_timezones\n")
sub(M,'''    email_notifications: bool | None = None

    @field_validator("email_notifications")''','''    email_notifications: bool | None = None
    time_zone: str | None = None

    @field_validator("time_zone")
    @classmethod
    def known_time_zone(cls, value: str | None) -> str:
        # Only runs for a value that was sent: leaving it out is fine
        if value not in TIME_ZONES:
            raise ValueError("unknown time zone")
        return value

    @field_validator("email_notifications")''')
sub(M,'''# Shared properties
class UserBase''','''# IANA names; `localtime` and `Factory` only mean something to the host
TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})


# Shared properties
class UserBase''')
sub(M,'''    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
''','''    # Says which day it is for this person
    time_zone: str = Field(
        default="UTC", max_length=64, sa_column_kwargs={"server_default": "UTC"}
    )
    created_at: datetime | None = Field(default_factory=get_datetime_utc)
    items: list[Item] = Relationship(
        back_populates="owner",
        cascade_delete=True,
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(M,'''    email_notifications: bool


class UsersPublic''','''    email_notifications: bool
    time_zone: str


class UsersPublic''')
sub(M,'''class ItemCreate(ItemBase):
    pass
''','''class ItemCreate(ItemBase):
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None
''')
sub(M,'''    description: str | None = Field(default=None, max_length=255)


# Database model, database table inferred from class name
class Item(''','''    description: str | None = Field(default=None, max_length=255)
    assignee_id: uuid.UUID | None = None
    due_on: date | None = None


# Database model, database table inferred from class name
class Item(''')
sub(M,'''    owner: User | None = Relationship(back_populates="items")
''','''    # Who is in charge: the owner or somebody with an edit share, or nobody
    assignee_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    due_on: date | None = None
    owner: User | None = Relationship(
        back_populates="items",
        sa_relationship_kwargs={"foreign_keys": "Item.owner_id"},
    )
''')
sub(M,'''    archived_at: datetime | None = None
    access: ItemAccess


class ItemsPublic''','''
... [16425 more characters]
````
<details><summary>result, 5832 chars</summary>

````
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST-02",
  "type": "behavior",
  "title": "Read an item's history",
  "expectation": "When somebody who can open the item (owner, edit, view, superuser) calls GET /items/{id}/history, they get {data, count} with one {action, by, at} per event of that item that they may see, newest first; count is all of those events regardless of skip and limit.",
  "constraints": [
    "`by` is the display name of the person who did it, as it is now.",
    "skip defaults to 0, limit to 100; a negative skip or limit, or a limit above 100, is 422. Events with the same time are ordered by id desc.",
    "An unknown item is 404 `Item not found`, no access 403 `Not enough permissions`."
  ],
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_access tests/api/routes/test_item_history.py::test_history_paging tests/api/routes/test_item_history.py::test_deactivated_and_deleted_people_are_former_members",
      "asserts": [
        "view, edit, owner, superuser read it; a stranger gets 403; unknown item 404",
        "newest first, skip and limit apply, count is the whole history of this item only, default 100, 101 refused"
      ]
    },
    {
      "command": "cd backend && pytest tests/api/routes/test_item_comments.py::test_superuser_learns_nothing",
      "asserts": [
        "count is the number of events the caller may see"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-EVENT"
    ]
  }
}
{
  "$schema": "https://ursus.invalid/schemas/node.schema.json",
  "id": "HIST-04",
  "type": "behavior",
  "title": "Sharing and unsharing are recorded",
  "expectation": "A new share records `shared`, a share whose permission changes records `permission_changed`, and ending a share (by owner, superuser or the recipient) records `unshared`, each by the caller; repeating a share with the same permission records nothing.",
  "verification": [
    {
      "command": "cd backend && pytest tests/api/routes/test_item_history.py::test_history_records_what_is_done tests/api/routes/test_item_history.py::test_saving_without_a_change_is_no_event tests/api/routes/test_item_history.py::test_refused_requests_are_not_recorded",
      "asserts": [
        "shared, permission_changed by a superuser, unshared by the recipient",
        "repeat and missing share record nothing"
      ]
    }
  ],
  "links": {
    "depends_on": [
      "DM-EVENT",
      "MA
... [3332 more characters]
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; alembic revision --autogenerate -m "Add item assignee and due date and user time zone" 2>&1 | tail -8; f=$(ls -t app/alembic/versions/*.py | head -1); cat $f; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1
````
<details><summary>result, 2660 chars</summary>

````
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.assignee_id'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'item.due_on'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_item_assignee_id' on '('assignee_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (assignee_id)(id) on table item
INFO  [alembic.autogenerate.compare.tables] Detected added column 'user.time_zone'
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'item'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/ab145ca76d7c_add_item_assignee_and_due_date_and_user_.py ...  done
"""Add item assignee and due date and user time zone

Revision ID: ab145ca76d7c
Revises: fc86abd1b9e1
Create Date: 2026-12-23 23:50:01.225392

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'ab145ca76d7c'
down_revision = 'fc86abd1b9e1'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('assignee_id', sa.Uuid(), nullable=True))
    op.add_column('item', sa.Column('due_on', sa.Date(), nullable=True))
    op.create_index(op.f('ix_item_assignee_id'), 'item', ['assignee_id'], unique=False)
    op.create_foreign_key(None, 'item', 'user', ['assignee_id'], ['id'], ondelete='SET NULL')
    op.add_column('user', sa.Column('time_zone', sqlmodel.sql.sqltypes.AutoString(length=64), server_default='UTC', nullable=False))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'time_zone')
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'item', type_='foreignkey')
    op.drop_index(op.f('ix_item_assignee_id'), table_name='item')
    op.drop_column('item', 'due_on')
    op.drop_column('item', 'assignee_id')
    # ### end Alembic commands ###
INFO 
... [160 more characters]
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend; f=app/alembic/versions/ab145ca76d7c*.py
python - <<'P'
import glob
p=glob.glob('app/alembic/versions/ab145*.py')[0]
s=open(p).read()
s=s.replace("create_foreign_key(None, 'item'","create_foreign_key('item_assignee_id_fkey', 'item'")
a=s.index('    # WARNING'); b=s.index("    op.drop_index(op.f('ix_item_assignee_id')")
s=s[:a]+"    op.drop_constraint('item_assignee_id_fkey', 'item', type_='foreignkey')\n"+s[b:]
open(p,'w').write(s)
P
cat >> /work/handoff/worklog.md <<'E'
- minor: alembic autogenerate rendered an unnamed foreign key, so the downgrade would have failed. Named it by hand (item_assignee_id_fkey).
E
cat > tests/scripts/test_migration_tasks.py <<'E'
import uuid
from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import inspect, text
from sqlmodel import Session

from app.core.db import engine

BACKEND = Path(__file__).parents[2]


def columns(table: str) -> set[str]:
    return {c["name"] for c in inspect(engine).get_columns(table)}


def test_migration_adds_task_columns_and_is_reversible(db: Session) -> None:
    # An open transaction of the test session would block the schema changes
    db.commit()
    config = Config(str(BACKEND / "alembic.ini"))
    config.set_main_option("script_location", str(BACKEND / "app" / "alembic"))
    user_id, item_id = uuid.uuid4(), uuid.uuid4()
    try:
        command.downgrade(config, "fc86abd1b9e1")
        assert not {"assignee_id", "due_on"} & columns("item")
        assert "time_zone" not in columns("user")
        with engine.begin() as connection:
            connection.execute(
                text(
                    'INSERT INTO "user" (id, email, is_active, is_superuser,'
                    " hashed_password) VALUES (:id, :email, true, false, 'x')"
                ),
                {"id": user_id, "email": f"{user_id}@example.com"},
            )
            connection.execute(
                text("INSERT INTO item (id, title, owner_id) VALUES (:id, 't', :o)"),
                {"id": item_id, "o": user_id},
            )

        command.upgrade(config, "head")

        with engine.connect() as connection:
            item = connection.execute(
                text("SELECT assignee_id, due_on FROM item WHERE id = :id"),
                {"id": item_id},
            ).one()
            zone = connection.execute(
                text('SELECT time_zone FROM "user" WHERE id = :id'), {"id": user_id}
            ).scalar_one()
        assert tuple(item) == (None, None)
        assert zone == "UTC"

        command.downgrade(config, "fc86abd1b9e1")
        assert not {"assignee_id", "due_on"} & columns("item")
        command.upgrade(config, "head")
        assert {"assignee_id", "due_on"} <= columns("item")
    finally:
        command.upgrade(config, "head")
        with engine.begin() as connection:
            connection.execute(
                text('DELETE FROM "user" WHERE id = :id'), {"id": 
... [17658 more characters]
````
<details><summary>result, 3449 chars</summary>

````
3 files reformatted, 45 files left unchanged
ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:173:25
    |
172 | def test_delete_own_or_any_as_owner(
173 |     client: TestClient, db: Session, shared: SharedItem
    |                         ^^
174 | ) -> None:
175 |     by_owner = comment(client, shared, shared.owner, "owner")
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_item_comments.py:213:25
    |
212 | def test_delete_needs_a_current_share(
213 |     client: TestClient, db: Session, shared: SharedItem
    |                         ^^
214 | ) -> None:
215 |     own = comment(client, shared, shared.viewer)
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_tasks.py:218:25
    |
217 | def test_assignee_name_is_never_an_address(
218 |     client: TestClient, db: Session, shared: SharedItem
    |                         ^^
219 | ) -> None:
220 |     assign(client, shared, shared.editor)
    |

ARG001 Unused function argument: `db`
   --> tests/api/routes/test_tasks.py:305:25
    |
304 | def test_mail_to_new_assignee(
305 |     client: TestClient, db: Session, shared: SharedItem, send_email: MagicMock
    |                         ^^
306 | ) -> None:
307 |     assign(client, shared, shared.editor, due_on="2031-03-09", title="<Fix>\n it")
    |

Found 4 errors.
tests/api/routes/test_notifications.py: 5 warnings
tests/api/routes/test_tasks.py: 25 warnings
tests/api/routes/test_users.py: 4 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    return self._jws.encode(

tests/api/routes/test_item_archive.py: 12 warnings
tests/api/routes/test_item_comments.py: 33 warnings
tests/api/routes/test_item_history.py: 9 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
tests/api/routes/test_items_sharing.py: 19 warnings
tests/api/routes/test_login.py: 2 warnings
tests/api/routes/test_names.py: 3 warnings
tests/api/routes/test_notifications.py: 6 warnings
tests/api/routes/test_tasks.py: 30 warnings
tests/api/routes/test_users.py: 25 warnings
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 
... [949 more characters]
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git status --short; pytest -q tests/api/routes/test_tasks.py -k 'changed_event or someone' 2>&1 | grep -E "Error|^E" | head -20
````
<details><summary>result, 1323 chars</summary>

````
 M app/api/main.py
 M app/api/routes/items.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../specgraph/graph.json
 M ../specgraph/nodes/data-models/DM-EVENT.json
 M ../specgraph/nodes/decisions/DEC-MAIL.json
 M ../specgraph/nodes/domain/DOM-ARCHIVE.json
 M ../specgraph/nodes/domain/DOM-HISTORY.json
 M ../specgraph/nodes/features/APP.json
 M ../specgraph/nodes/policies/POL-MAIL.json
?? app/alembic/versions/ab145ca76d7c_add_item_assignee_and_due_date_and_user_.py
?? app/api/routes/tasks.py
?? app/email-templates/item_assigned.html
?? tests/api/routes/test_tasks.py
?? tests/scripts/test_migration_tasks.py
?? ../packages/react-email/emails/item_assigned.tsx
?? ../specgraph/nodes/behaviors/TASK-01.json
?? ../specgraph/nodes/behaviors/TASK-02.json
?? ../specgraph/nodes/behaviors/TASK-03.json
?? ../specgraph/nodes/behaviors/TASK-04.json
?? ../specgraph/nodes/behaviors/TASK-05.json
?? ../specgraph/nodes/behaviors/TASK-06.json
?? ../specgraph/nodes/data-models/DM-TASK.json
?? ../specgraph/nodes/features/TASKS.json
?? ../specgraph/nodes/policies/POL-DAYS.json
E       AttributeError: 'str' object has no attribute 'value'
tests/api/routes/test_tasks.py:56: AttributeError
E       AttributeError: 'str' object has no attribute 'value'
tests/api/routes/test_tasks.py:56: AttributeError
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/(e.action.value, e.actor_id)/(str(e.action), e.actor_id)/' tests/api/routes/test_tasks.py; sed -i 's/client: TestClient, db: Session, shared: SharedItem\(, send_email: MagicMock\)\?$/&/' tests/api/routes/test_tasks.py
python - <<'P'
p='tests/api/routes/test_tasks.py'
s=open(p).read()
for name in ['test_assignee_name_is_never_an_address','test_mail_to_new_assignee']:
    i=s.index(f'def {name}('); j=s.index(') -> None:',i)
    s=s[:i]+s[i:j].replace(' db: Session,','')+s[j:]
open(p,'w').write(s)
P
ruff format tests/api/routes/test_tasks.py; ruff check tests/api/routes/test_tasks.py tests/scripts app; pytest -q tests/api/routes/test_tasks.py tests/scripts -p no:warnings 2>&1 | tail -8
````
<details><summary>result, 140 chars</summary>

````
1 file left unchanged
All checks passed!
...........................                                              [100%]
27 passed in 22.68s
````
</details>

**20. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 285,400p tests/api/routes/test_item_history.py
````
<details><summary>result, 3244 chars</summary>

````
    response = client.put(
        f"{API}/items/{item_id}",
        headers=headers_for(client, db, editor),
        json={"title": "Coffee"},
    )
    assert response.status_code == 200
    assert history(client, headers, item_id)[0] == ("changed", "Eddie")

    url = f"{API}/users/{editor.id}"
    response = client.patch(
        url, headers=superuser_token_headers, json={"is_active": False}
    )
    assert response.status_code == 200
    # Deactivation ends no share and is not an event of the item
    assert history(client, headers, item_id)[0] == ("changed", "Former member")
    assert len(history(client, headers, item_id)) == 3

    assert client.delete(url, headers=superuser_token_headers).status_code == 200
    assert history(client, headers, item_id)[:2] == [
        ("unshared", first_superuser_name(db)),
        ("changed", "Former member"),
    ]


def first_superuser_name(db: Session) -> str:
    user = crud.get_user_by_email(session=db, email=settings.FIRST_SUPERUSER)
    return crud.display_name(user)


def run_at_once(action: Callable[[Session], object], workers: int = 8) -> None:
    barrier = Barrier(workers)

    def work(_: int) -> None:
        with Session(engine) as session:
            barrier.wait()
            action(session)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(work, range(workers)))


def test_concurrent_requests_record_each_change_once(db: Session) -> None:
    item = create_random_item(db)
    item_id, owner_id = item.id, item.owner_id
    recipient_id = make_user(db).id

    def rename(session: Session) -> None:
        db_item = session.get_one(Item, item_id)
        crud.update_item(
            session=session,
            db_item=db_item,
            item_in=ItemUpdate(title="Same new title"),
            actor_id=owner_id,
        )

    def share_as(permission: SharePermission) -> Callable[[Session], object]:
        return lambda session: crud.set_item_share(
            session=session,
            item_id=item_id,
            user_id=recipient_id,
            permission=permission,
            actor_id=owner_id,
        )

    def unshare(session: Session) -> None:
        crud.remove_item_share(
            session=session, item_id=item_id, user_id=recipient_id, actor_id=owner_id
        )

    run_at_once(rename)
    run_at_once(share_as(SharePermission.view))
    run_at_once(share_as(SharePermission.edit))
    run_at_once(unshare)
    assert sorted(event.action for ev
... [744 more characters]
````
</details>

Feature works and the new tests pass. Now I'm adding tests for races and tie order, then breaking the code on purpose to check the tests catch it.


**21. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'P'
p='tests/api/routes/test_tasks.py'
s=open(p).read()
s=s.replace('''import uuid
from collections.abc import Generator
''','''import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor, TimeoutError
''')
s=s.replace('import pytest\nfrom fastapi.testclient import TestClient\n','import pytest\nfrom fastapi import HTTPException\nfrom fastapi.testclient import TestClient\n')
s=s.replace('from app.core.config import settings\n','from app.core.config import settings\nfrom app.core.db import engine\n')
s=s.replace('from app.models import Item, ItemCreate, ItemEvent, SharePermission, User','''from app.models import (
    Item,
    ItemCreate,
    ItemEvent,
    ItemUpdate,
    SharePermission,
    User,
)''')
s=s.replace('''# Mail


''','''def test_assignee_keeps_the_item_while_still_editor(
    client: TestClient, db: Session, shared: SharedItem
) -> None:
    assign(client, shared, shared.editor)
    r = client.post(
        f"{shared.url}/shares",
        headers=shared.owner.headers,
        json={"email": shared.editor.user.email, "permission": "edit"},
    )
    assert r.status_code == 200
    assert stored(db, shared.item.id).assignee_id == shared.editor.user.id


@pytest.mark.parametrize("change", ["unshare", "delete account"])
def test_assignee_loses_access_while_being_assigned(
    client: TestClient, db: Session, change: str
) -> None:
    shared = create_shared_item(client, db)
    item_id, owner_id = shared.item.id, shared.owner.user.id
    editor_id = shared.editor.user.id

    def assign_now() -> int:
        with Session(engine) as session:
            try:
                crud.update_item(
                    session=session,
                    db_item=session.get_one(Item, item_id),
                    item_in=ItemUpdate(assignee_id=editor_id),
                    actor_id=owner_id,
                )
            except HTTPException as error:
                return error.status_code
            return 200

    with Session(engine) as session, ThreadPoolExecutor() as pool:
        # The other change is under way: made, but not committed yet
        with patch.object(session, "commit", session.flush):
            if change == "unshare":
                crud.remove_item_share(
                    session=session,
                    item_id=item_id,
                    user_id=editor_id,
                    actor_id=owner_id,
                )
            else:
                crud.delete_user(
                    session=session,
                    db_user=session.get_one(User, editor_id),
                    actor_id=owner_id,
                )
        future = pool.submit(assign_now)
        with pytest.raises(TimeoutError):
            future.result(timeout=1)
        session.commit()
        assert future.result(timeout=10) == 400
    assert stored(db, item_id).assignee_id is None


def test_superuser_sets_for_others(
    client: Test
... [5697 more characters]
````
<details><summary>result, 895 chars</summary>

````
1 file left unchanged
All checks passed!
...............................                                          [100%]
31 passed in 26.06s
SURVIVED 5 app/crud.py if item.assignee_id != user_id or item.owner_id == user_id: -> if item.assignee_id != user_id:
Command did not complete within its 600s timeout and was moved to the background (ID: b835f8o73). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/55019233-71ad-4465-b7a6-f07c1426195b/tasks/b835f8o73.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /work/full-stack-fastapi-template/backend; directory changes made by the backgrounded command do not apply to subsequent commands.
````
</details>

**22. Bash** 
````
sleep 420; cat /tmp/claude-0/-work-full-stack-fastapi-template/55019233-71ad-4465-b7a6-f07c1426195b/tasks/b835f8o73.output
````
<details><summary>result, 282 chars</summary>

````
1 file left unchanged
All checks passed!
...............................                                          [100%]
31 passed in 26.06s
SURVIVED 5 app/crud.py if item.assignee_id != user_id or item.owner_id == user_id: -> if item.assignee_id != user_id:

[exited with code 124]
````
</details>

**23. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'P'
src=open('/tmp/mut.py').read()
ns={}
M=eval(src[src.index('M=[')+2:src.index('\nfor i,')])
for i,(p,a,b) in enumerate(M):
    s=open(p).read()
    if s.count(a)!=1: print('not intact',i,p,repr(a[:60]),s.count(a))
P
git diff --stat; psql "${DATABASE_URL/+psycopg/}" -Atc "select pid,state,left(query,80) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 905 chars</summary>

````
not intact 31 app/api/routes/tasks.py 'le=100)] = 100' 0
not intact 32 app/api/routes/tasks.py 'le=100)] = 100' 0
 backend/app/api/main.py                   |   2 +
 backend/app/api/routes/items.py           |  69 ++++++++++++---
 backend/app/api/routes/users.py           |   6 +-
 backend/app/crud.py                       | 142 ++++++++++++++++++++++++++++--
 backend/app/models.py                     |  56 +++++++++++-
 backend/app/utils.py                      |  25 +++++-
 specgraph/graph.json                      |  45 ++++++++++
 specgraph/nodes/data-models/DM-EVENT.json |   2 +-
 specgraph/nodes/decisions/DEC-MAIL.json   |   5 +-
 specgraph/nodes/domain/DOM-ARCHIVE.json   |   2 +-
 specgraph/nodes/domain/DOM-HISTORY.json   |   2 +-
 specgraph/nodes/features/APP.json         |   3 +-
 specgraph/nodes/policies/POL-MAIL.json    |   6 ++
 13 files changed, 332 insertions(+), 33 deletions(-)
````
</details>

**24. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/tasks.py | sed -n 12,55p
````
<details><summary>result, 1288 chars</summary>

````
@router.get("/", response_model=TasksPublic)
def read_tasks(
    session: SessionDep,
    current_user: CurrentUser,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=0, le=100)] = 50,
) -> Any:
    """
    Retrieve the items assigned to you, the earliest due first.
    """
    filters = [
        col(Item.assignee_id) == current_user.id,
        col(Item.archived_at).is_(None),
    ]
    count_statement = select(func.count()).select_from(Item).where(*filters)
    count = session.exec(count_statement).one()
    statement = (
        select(Item)
        .where(*filters)
        .order_by(
            col(Item.due_on).asc().nulls_last(),
            col(Item.created_at).desc(),
            col(Item.id).desc(),
        )
        .offset(skip)
        .limit(limit)
    )
    items = session.exec(statement).all()
    accesses = crud.get_item_accesses(session=session, user=current_user, items=items)
    today = crud.today_for(current_user)
    tasks = [
        TaskPublic(
            **item.model_dump(),
            overdue=item.due_on is not None and item.due_on < today,
        )
        for item in crud.to_items_public(
            session=session, items=items, accesses=accesses
        )
    ]
    return TasksPublic(data=tasks, count=count)
````
</details>

That was only my 10-minute limit, not a hang. It left one mutation in `tasks.py`; I'm restoring it, dropping the one dead condition it found, and running the rest.


**25. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -i 's/Query(ge=0, le=100)\] = 50,/Query(ge=0, le=100)] = 100,/' app/api/routes/tasks.py
python - <<'P'
p='app/crud.py'
s=open(p).read()
a='if item.assignee_id != user_id or item.owner_id == user_id:'
assert a in s
s=s.replace(a,'if item.assignee_id != user_id:')
s=s.replace('''    For somebody who lost edit access: if the item was theirs to do, it is
    nobody's now.''','''    For somebody whose share ended or became view (never the owner, who has
    none): if the item was theirs to do, it is nobody's now.''')
open(p,'w').write(s)
P
sed -i 's/^for i,(p,a,b) in enumerate(M):/for i,(p,a,b) in list(enumerate(M))[32:]:/' /tmp/mut.py; grep -c 'list(enumerate' /tmp/mut.py; timeout 500 python /tmp/mut.py; grep -n "le=100\|due_on < today" app/api/routes/tasks.py; grep -n "TIME_ZONES\|Factory\|astimezone" app/models.py app/crud.py
````
<details><summary>result, 460 chars</summary>

````
1
done 37
18:    limit: Annotated[int, Query(ge=0, le=100)] = 100,
46:            overdue=item.due_on is not None and item.due_on < today,
app/models.py:15:# IANA names; `localtime` and `Factory` only mean something to the host
app/models.py:16:TIME_ZONES = frozenset(available_timezones() - {"localtime", "Factory"})
app/models.py:57:        if value not in TIME_ZONES:
app/crud.py:116:    return get_datetime_utc().astimezone(ZoneInfo(user.time_zone)).date()
````
</details>

**26. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'P'
import json
def add(p,v):
    d=json.load(open(p)); d['verification'].append(v); open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
add('specgraph/nodes/domain/DOM-HISTORY.json',{"command":"cd backend && pytest tests/api/routes/test_tasks.py -k 'loses or changed_event'","asserts":["losing access records one unassigned event and a save that changes assignee or due date one changed event"]})
add('specgraph/nodes/domain/DOM-ARCHIVE.json',{"command":"cd backend && pytest tests/api/routes/test_tasks.py -k 'error_order or order_paging or loses_account'","asserts":["assignee and due date of an archived item cannot be set, it is not among the tasks, and account deletion unassigns it"]})
def edit(p,f):
    d=json.load(open(p)); f(d); open(p,'w').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def v(d): d['verification'][0]['asserts'].append("an assignment meeting a simultaneous removal of the share or account is refused")
edit('specgraph/nodes/behaviors/TASK-03.json',lambda d:(v(d), d['verification'][0].__setitem__('command',"cd backend && pytest tests/api/routes/test_tasks.py -k 'loses or keeps'")))
def t2(d):
    d['verification'][0]['command']="cd backend && pytest tests/api/routes/test_tasks.py -k 'set or assignee'"
    d['verification'][0]['asserts'].append("a superuser can set both on somebody else's item")
edit('specgraph/nodes/behaviors/TASK-02.json',t2)
P
ursus fmt; ursus check --strict; ursus fmt --check && echo fmtok; ursus affected --since HEAD
for k in "loses or keeps" "set or assignee" "loses or changed_event" "error_order or order_paging or loses_account" "overdue or day" "list or overdue" mail time_zone; do echo "== $k"; (cd backend && pytest tests/api/routes/test_tasks.py -k "$k" -p no:warnings -q 2>&1 | tail -1); done
cd backend; pytest -q -p no:warnings 2>&1 | tail -4; mypy app; ty check app; ruff check app; ruff format app --check; ruff check tests/api/routes/test_tasks.py tests/scripts; alembic check 2>&1|tail -1; cd ../packages/react-email; npx --no-install biome check emails/item_assigned.tsx 2>&1 | tail -15; cd ../..; git status --short
````
<details><summary>result, 3086 chars</summary>

````
0 file(s) changed
ok: 0 error(s), 0 warning(s)
fmtok
Changed: DEC-MAIL, DOM-HISTORY, DM-EVENT, DOM-ARCHIVE, TASKS, POL-DAYS, DM-TASK, TASK-01, TASK-02, TASK-03, TASK-04, TASK-06, TASK-05
Changed, but not in what they say: APP, POL-MAIL

Not edited, but built on a change. Read each one:
HIST-01	Migration adds the history table, empty, and is reversible	via DM-EVENT
HIST-02	Read an item's history	via DM-EVENT
HIST-03	Creating and changing an item is recorded	via DM-EVENT
HIST-04	Sharing and unsharing are recorded	via DM-EVENT

Changed or removed rules, with the nodes they bind or bound that were not edited. Run the rule's verification over the code and read the nodes it concerns:
DEC-MAIL	Notification mails are sent in the background and may fail silently	binds 11 nodes
DOM-HISTORY	Item history is complete	binds 48 nodes
DOM-ARCHIVE	Archived items are out of the way and frozen	binds 48 nodes
POL-DAYS	A day is the reader's day	binds 48 nodes

(`--json` names every node; `ursus affected ID` those that the rule ID binds now)
== loses or keeps
9 passed, 22 deselected in 13.63s
== set or assignee
18 passed, 13 deselected in 20.50s
== loses or changed_event
9 passed, 22 deselected in 12.82s
== error_order or order_paging or loses_account
4 passed, 27 deselected in 5.66s
== overdue or day
4 passed, 27 deselected in 1.60s
== list or overdue
8 passed, 23 deselected in 4.09s
== mail
4 passed, 27 deselected in 3.86s
== time_zone
2 passed, 29 deselected in 0.86s
........................................................................ [ 35%]
........................................................................ [ 70%]
.............................................................            [100%]
205 passed in 101.85s (0:01:41)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
22 files already formatted
All checks passed!
No new upgrade operations detected.
Checked 1 file in 3ms. No fixes applied.
 M backend/app/api/main.py
 M backend/app/api/routes/items.py
 M backend/app/api/routes/users.py
 M backend/app/crud.py
 M backend/app/models.py
 M backend/app/utils.py
 M specgraph/graph.json
 M specgraph/nodes/data-models/DM-EVENT.json
 M specgraph/nodes/decisions/DEC-MAIL.json
 M specgraph/nodes/domain/DOM-ARCHIVE.json
 M specgraph/nodes/domain/DOM-HISTORY.json
 M specgraph/nodes/features/APP.json
 M specgraph/nodes/policies/POL-MAIL.json
?? backend/app/alembic/versions/ab145ca76d7c_add_item_assignee_and_due_date_and_user_.py
?? backend/app/
... [586 more characters]
````
</details>

One thing to fix before committing: `update_item` no longer calls `lock_item_for_change`, and the archive rule requires every change to call it.


**27. Bash** 
````
cd /work/full-stack-fastapi-template; python - <<'P'
p='backend/app/crud.py'
s=open(p).read()
a='''        raise HTTPException(status_code=403, detail="Not enough permissions")
    check_not_archived(db_item)
    new_assignee_id'''
assert a in s
s=s.replace(a,'''        raise HTTPException(status_code=403, detail="Not enough permissions")
    db_item = lock_item_for_change(session=session, item_id=db_item.id)
    new_assignee_id''')
open(p,'w').write(s)
P
cat >> /work/handoff/worklog.md <<'E'
- minor (guess): the request says assignee/due date are "set like the title", which edit shares may change; DOM-ACCESS reserves "who is in charge of it" and everything but title/description for the owner. Followed the rule: PUT, but owner access only.
- minor: my own mutation-check script exceeded the 10-minute command limit and was killed before restoring a mutated line in an untracked file (git diff did not show it). Found by re-matching the mutation strings; restored.
E
cd backend && pytest -q -p no:warnings 2>&1 | tail -3 && mypy app && ty check app && ruff check app && ruff format app --check && cd .. && ursus check --strict && git add -A && git commit -q -F - <<'E'
Add assignee and due date to items, a task list and time zones

Items get assignee_id and due_on, set through POST /items/ and
PUT /items/{id}; answers carry assignee_name. GET /tasks/ lists what is
assigned to the caller, with `overdue` by the day in their time_zone
(new setting in /users/me). A new assignee is told by mail. Losing edit
access or the account unassigns, recorded as `unassigned`.

Open decisions:
- Only owner access changes assignee_id/due_on, unchanged values pass; alternative: edit shares too, like the title (DOM-ACCESS, TASK-02)
- Deactivated accounts stay and can be assigned, without mail; alternative: unassign or refuse (TASK-02, TASK-03)
- Unassignment by lost access has its own history action; alternative: `changed` (TASK-03)
- Mail only for a new assignee, not for a changed due date (TASK-04)
- Ties in /tasks/ newest created first (TASK-05)
- time_zone only in /users/me, zoneinfo names matched exactly (TASK-06)
E
ursus sync --code backend/app packages/react-email; git status --short; git log --oneline | head -1
````
<details><summary>result, 445 chars</summary>

````
........................................................................ [ 70%]
.............................................................            [100%]
205 passed in 63.59s (0:01:03)
Success: no issues found in 22 source files
All checks passed!
All checks passed!
22 files already formatted
ok: 0 error(s), 0 warning(s)
ok: 0 of 1 change(s) break the spec/code rule
2825bb9 Add assignee and due date to items, a task list and time zones
````
</details>

Items now have an assignee and a due date, `GET /api/v1/tasks/` lists what is assigned to you, and users can set `time_zone` in `/users/me`. It's all in one commit (`2825bb9`), code and spec graph together.

**What was built**
- `assignee_id` and `due_on` are set through `POST /items/` and `PUT /items/{id}`, `null` clears them, and answers include `assignee_name`.
- Only the owner or someone with an `edit` share can be assigned; anyone else gets 400.
- Removing that share, reducing it to `view`, or deleting the account unassigns the item and records `unassigned` in its history.
- A new assignee gets a mail with the title and due date. People with mails switched off get none, and nobody is mailed about assigning themselves.
- `/tasks/` sorts by earliest due date, undated last. `overdue` uses today's date in your own time zone.
- There is a database migration, a new mail template, and new spec nodes `TASKS`, `TASK-01` to `TASK-06`, `DM-TASK` and `POL-DAYS`.

**Decisions for you to check**
- **Editors can't change the assignee or due date.** You asked for them to be set "like the title", which editors can change. The existing access rule reserves who is in charge, and everything except title and description, for the owner and superusers. I followed the rule, so an editor gets 403; sending the current values back unchanged is accepted.
- **Superusers** can set both fields on any item, but can only be assigned one if they own it or have an `edit` share.
- **Deactivated accounts** keep their assignments and can still be assigned. They show as `Former member` and get no mail.
- **Mail** goes out only when the assignee changes, not when just the due date moves.
- **Archived items** don't appear in `/tasks/`.
- **Limits:** `/tasks/` returns at most 100 entries, and a higher `limit` is refused with 422.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 205 passed |
| `mypy app`, `ty check app` | clean |
| `ruff check app`, `ruff format app --check` | clean |
| `alembic check` | no differences |
| `ursus check --strict`, `ursus sync` | ok |

I also broke the new code on purpose, one line at a time, to see whether the tests noticed. They missed one condition, which could never apply, so I removed it. The last change, restoring the archive lock in `update_item`, came after that exercise; the full suite passed afterwards.

The frontend client was not regenerated, since the project rules keep this to the backend. Time zone names come from the server's own time zone database, so a host without one would need the `tzdata` package.

The work log is in `/work/handoff/worklog.md`.
