# 3 / build


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -15; git status --short; ls; ls backend backend/app backend/app/* backend/tests backend/tests/* frontend/src frontend/src/* ; cat CLAUDE.md AGENTS.md backend/README.md CONTRIBUTING.md 2>/dev/null; ls /work/handoff
````
<details><summary>result, 10056 chars</summary>

````
011cac1 Initial commit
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
uv.lock
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py
frontend/src/index.css
frontend/src/main.tsx
frontend/src/routeTree.gen.ts
frontend/src/utils.ts
frontend/src/vite-env.d.ts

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

backend/app/alembic:
README
env.py
script.py.mako
versions

backend/app/api:
__init__.py
deps.py
main.py
routes

backend/app/core:
__init__.py
config.py
db.py
security.py

backend/app/email-templates:
item_shared.html
new_account.html
reset_password.html
test_email.html

backend/app/frontend:
index.html

backend/tests:
__init__.py
api
conftest.py
crud
scripts
utils

backend/tests/api:
__init__.py
routes

backend/tests/crud:
__init__.py
test_user.py

backend/tests/scripts:
__init__.py

backend/tests/utils:
__init__.py
item.py
user.py
utils.py

frontend/src:
client
components
hooks
index.css
lib
main.tsx
routeTree.gen.ts
routes
utils.ts
vite-env.d.ts

frontend/src/client:
client
client.gen.ts
core
index.ts
sdk.gen.ts
types.gen.ts

frontend/src/components:
Admin
Common
Items
Pending
Sidebar
UserSettings
theme-provider.tsx
ui

frontend/src/hooks:
useAuth.ts
useCopyToClipboard.ts
useCustomToast.ts
useMobile.ts

frontend/src/lib:
utils.ts

frontend/src/routes:
__root.tsx
_layout
_layout.tsx
login.tsx
recover-password.tsx
reset-password.tsx
signup.tsx
# FastAPI Project - Backend

## Requirements

* [Docker](https://www.docker.com/).
* [uv](https://docs.astral.sh/uv/) for Python package and environment management.

## Local Development

Run the backend locally and connect it to PostgreSQL in Docker Compose.

From the project root, start PostgreSQL and Mailpit:

```console
$ docker compose up -d db mailpit
```

Then, from `./backend/`, install the dependencies, prepare the database, and start the development server:

```console
$ uv sync
$ uv run bash scripts/prestart.sh
$ uv run fastapi dev
```

The API is available at `http://localhost:8000`, with automatic interactive docs at `http://localhost:800
... [7556 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rniE "share" --include=*.py --include=*.ts --include=*.tsx --include=*.mjml --include=*.html --include=*.json --include=*.md --include=*.yml --include=*.sh -l . | grep -v node_modules
````
<details><summary>result, 18485 chars</summary>

````
./development.md
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/sqlite/provision.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/sqlite/pysqlite.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/sqlite/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/oracle/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/psycopg.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/pg_catalog.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/json.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/postgresql/named_types.py
./.venv/lib/python3.14/site-packages/sqlalchemy/dialects/mysql/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/testing/suite/test_reflection.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/compiler.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/elements.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/selectable.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/util.py
./.venv/lib/python3.14/site-packages/sqlalchemy/sql/traversals.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/loading.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/query.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/session.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/mapper.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/strategies.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/decl_api.py
./.venv/lib/python3.14/site-packages/sqlalchemy/orm/scoping.py
./.venv/lib/python3.14/site-packages/sqlalchemy/event/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/event/api.py
./.venv/lib/python3.14/site-packages/sqlalchemy/engine/processors.py
./.venv/lib/python3.14/site-packages/sqlalchemy/engine/_py_processors.py
./.venv/lib/python3.14/site-packages/sqlalchemy/engine/result.py
./.venv/lib/python3.14/site-packages/sqlalchemy/engine/create.py
./.venv/lib/python3.14/site-packages/sqlalchemy/engine/base.py
./.venv/lib/python3.14/site-packages/sqlalchemy/util/typing.py
./.venv/lib/python3.14/site-packages/sqlalchemy/util/queue.py
./.venv/lib/python3.14/site-packages/sqlalchemy/log.py
./.venv/lib/python3.14/site-packages/mypyc/common.py
./.venv/lib/python3.14/site-packages/mypyc/ir/deps.py
./.venv/lib/python3.14/site-packages/mypyc/ir/ops.py
./.venv/lib/python
... [15985 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/routes/item_shares.py app/api/routes/items.py app/api/main.py app/api/deps.py app/utils.py
````
<details><summary>result, 26027 chars</summary>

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
... [23527 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cd backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py; cat app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; ls app/alembic/versions; alembic heads; alembic current; alembic check; cat pyproject.toml scripts/*.sh
````

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/item_shared.tsx backend/app/email-templates/item_shared.html package.json packages/react-email/package.json; ls packages/react-email packages/react-email/*; cat development.md; cat .pre-commit-config.yaml; ls hooks scripts .github .github/workflows; cat scripts/generate-client.sh; ls frontend frontend/node_modules node_modules | head -40; which bun node
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (39.4KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/16d384df-6ddb-426d-9f15-07038a2ea37c/tool-results/b7unt2cn3.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>
<details><summary>result, 17600 chars</summary>

````
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ItemSharedProps = {
  project_name: string
  item_title: string
  shared_by: string
  link: string
}

export default function ItemShared({
  project_name = "{{ project_name }}",
  item_title = "{{ item_title }}",
  shared_by = "{{ shared_by }}",
  link = "{{ link }}",
}: ItemSharedProps) {
  return (
    <Layout
      title={`${project_name} - Item shared with you`}
      preview={`An item was shared with you on ${project_name}`}
      project_name={project_name}
    >
      <Heading>An item was shared with you</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        You have been given access to an item on {project_name}:
      </Text>
      <Callout>
        <Detail label="Item" value={item_title} />
        <Detail label="Shared by" value={shared_by} />
      </Callout>
      <Text style={bodyTextStyle}>Sign in to your dashboard to see it:</Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
    </Layout>
  )
}

const bodyTextStyle = {
  color: "#334155",
  fontSize: "15px",
  lineHeight: "26px",
  margin: "0 0 18px",
}

const supportingTextStyle = {
  color: "#64748b",
  fontSize: "14px",
  lineHeight: "23px",
  margin: "0 0 16px",
}
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ 
... [15100 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py
````
<details><summary>result, 16902 chars</summary>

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
... [14402 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py
````
<details><summary>result, 17536 chars</summary>

````
import uuid
from datetime import timedelta
from typing import Any

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import event
from sqlmodel import Session, func, select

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
USERS = f"{settings.API_V1_STR}/users"


def headers_for(client: TestClient, db: Session, user: User) -> dict[str, str]:
    return authentication_token_from_email(client=client, email=user.email, db=db)


def share_item(
    db: Session, item: Item, user: User, permission: SharePermission
) -> None:
    db.add(ItemShare(item_id=item.id, user_id=user.id, permission=permission))
    db.commit()


def make_item(db: Session, owner: User, **fields: Any) -> Item:
    item = Item(title=random_lower_string(), owner_id=owner.id, **fields)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def make_superuser(db: Session) -> User:
    user_in = UserCreate(
        email=random_email(), password=random_lower_string(), is_superuser=True
    )
    return crud.create_user(session=db, user_create=user_in)


def count_shares(db: Session, *, item_id: uuid.UUID) -> int:
    db.expire_all()
    statement = (
        select(func.count()).select_from(ItemShare).where(ItemShare.item_id == item_id)
    )
    return db.exec(statement).one()


def list_items(
    client: TestClient, headers: dict[str, str], **params: Any
) -> dict[str, Any]:
    response = client.get(f"{ITEMS}/", headers=headers, params=params)
    assert response.status_code == 200
    content: dict[str, Any] = response.json()
    return content


def entries(content: dict[str, Any]) -> dict[str, str]:
    return {item["id"]: item["access"] for item in content["data"]}


def test_shares_removed_with_item(client: TestClient, db: Session) -> None:
    item = create_random_item(db)
    item_id = item.id
    owner = db.get_one(User, item.owner_id)
    share_item(db, item, create_random_user(db), SharePermission.view)
    share_item(db, item, create_random_user(db), SharePermission.edit)

    response = client.delete(
        f"{ITEMS}/{item_id}", headers=headers_for(cli
... [15036 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/c7da77eb8a43_add_itemshare_table.py; ls app/alembic/versions; alembic heads; alembic current; alembic check; cat pyproject.toml scripts/*.sh; cat ../pyproject.toml; head -40 ../release-notes.md
````

**9. Bash** 
````
cd /work/full-stack-fastapi-template; bun --version; ls ~/.bun/install/cache 2>/dev/null | head; grep -niE "share" frontend/src -r --include=*.tsx --include=*.ts | cut -c1-160 | head -20; which prek; git config --get core.hooksPath; ls .git/hooks | grep -v sample; pytest -q 2>&1 | tail -20
````
<details><summary>result, 11121 chars</summary>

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
1a31ce608336_add_cascade_delete_relationships.py
9c0a54914c78_add_max_length_for_string_varchar_.py
c7da77eb8a43_add_itemshare_table.py
d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
e2412789c190_initialize_models.py
fe56fa70289e_add_created_at_to_user_and_item.py
c7da77eb8a43 (head)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
c7da77eb8a43 (head)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please ch
... [8621 more characters]
````
</details>
<details><summary>result, 1560 chars</summary>

````
1.4.4
@babel
@biomejs
@corvu
@esbuild
@floating-ui
@hey-api
@hookform
@img
@internationalized
@jridgewell
/work/full-stack-fastapi-template/.venv/bin/prek
E       For further information visit https://errors.pydantic.dev/2.14/v/missing
E   FIRST_SUPERUSER
E     Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_4fc946'}, input_type=dict]
E       For further information visit https://errors.pydantic.dev/2.14/v/missing
E   FIRST_SUPERUSER_PASSWORD
E     Field required [type=missing, input_value={'DATABASE_URL': 'postgre...alhost:5432/app_4fc946'}, input_type=dict]
E       For further information visit https://errors.pydantic.dev/2.14/v/missing
=============================== warnings summary ===============================
.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/anyio/pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
ERROR backend/tests - pydantic_core._pydantic_core.ValidationError: 4 validat...
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 warning, 1 error in 1.19s
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; pytest -q -p no:cacheprovider 2>&1 | tail -5; cd ..; git status --short --ignored | head; bun install --frozen-lockfile 2>&1 | tail -15; git status --short; cat backend/app/core/config.py | sed -n 80,130p; cat .gitignore frontend/.gitignore
````
<details><summary>result, 1499 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
103 passed, 140 warnings in 17.22s
!! .pytest_cache/
!! .venv/
!! .vscode/launch.json
!! backend/app/frontend/
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [282.00ms]
    def _enforce_non_default_secrets(self) -> Self:
        self._check_default_secret("SECRET_KEY", self.SECRET_KEY)
        for host in self.DATABASE_URL.hosts():
            self._check_default_secret("DATABASE_URL password", host["password"])
        self._check_default_secret(
            "FIRST_SUPERUSER_PASSWORD", self.FIRST_SUPERUSER_PASSWORD
        )

        return self


settings = Settings()  # type: ignore # ty: ignore[unused-ignore-comment]
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
# Logs
logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

node_modules
dist
dist-ssr
*.local
openapi.json

# Editor directories and files
.vscode/*
!.vscode/extensions.json
.idea
.DS_Store
*.suo
*.ntvs*
*.njsproj
*.sln
*.sw?
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
/playwright/.auth/
````
</details>

**11. Bash** 
````
cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path)
    s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "backend/app/models.py"
sub(m, '''# Database model, no ORM relationships: rows are removed by database cascades
class''', '''class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# Database model, no ORM relationships: rows are removed by database cascades.
# A row with `expires_at` is an invitation: it grants nothing, and once that time
# has passed it counts as never sent. Without it, the share is accepted.
class''')
sub(m, '''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when sharing''', '''    created_at: datetime = Field(default_factory=get_datetime_utc)
    expires_at: datetime | None = None
    # Who sent the invitation; empty for older shares or if that account is gone
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", index=True, ondelete="SET NULL"
    )


# Properties to receive when sharing''')
sub(m, '''    permission: SharePermission


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int
''', '''    permission: SharePermission
    status: ShareStatus
    expires_at: datetime | None


class ItemSharesPublic(SQLModel):
    data: list[ItemSharePublic]
    count: int


# An open invitation, as the invited user sees it
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int
''')

c = "backend/app/crud.py"
sub(c, '''from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, select, update
''', '''from collections.abc import Sequence
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update
''')
sub(c, '''def _item_access(''', '''INVITATION_LIFETIME = timedelta(days=14)


def share_is_accepted() -> ColumnElement[bool]:
    """Only accepted shares grant access."""
    return col(ItemShare.expires_at).is_(None)


def invitation_is_open(now: datetime) -> ColumnElement[bool]:
    return col(ItemShare.expires_at) > now


def share_exists(now: datetime) -> ColumnElement[bool]:
    """Accepted or open: a lapsed invitation counts as never sent."""
    return or_(share_is_accepted(), invitation_is_open(now))


def _item_access(''')
sub(c, '''    share = session.get(ItemShare, (item.id, user.id))
    return''', '''    statement = select(ItemShare).where(
        ItemShare.item_id == item.id,
        ItemShare.user_id == user.id,
        share_is_accepted(),
    
... [12449 more characters]
````
<details><summary>result, 2928 chars</summary>

````
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.schemas
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.tables
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.types
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.constraints
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
INFO  [alembic.autogenerate.compare.tables] Detected added column 'itemshare.expires_at'
INFO  [alembic.autogenerate.compare.tables] Detected added column 'itemshare.invited_by_id'
INFO  [alembic.autogenerate.compare.constraints] Detected added index 'ix_itemshare_invited_by_id' on '('invited_by_id',)'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (invited_by_id)(id) on table itemshare
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py ...  done
 M app/api/main.py
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/crud.py
 M app/models.py
 M app/utils.py
 M ../packages/react-email/emails/item_shared.tsx
?? app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
?? app/api/routes/invitations.py
"""Add invitation columns to itemshare

Revision ID: 65bdd7b5fb23
Revises: c7da77eb8a43
Create Date: 2026-12-22 18:37:05.660001

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '65bdd7b5fb23'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('itemshare', sa.Column('expires_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
    op.create_foreign_key(None, 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    # WARNING: constraint nam
... [428 more characters]
````
</details>

I've written the model, the routes and the email source. Now I'm tidying the generated migration, then writing tests.


**12. Bash** 
````
cat > app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py <<'EOF'
"""Add invitation columns to itemshare

Revision ID: 65bdd7b5fb23
Revises: c7da77eb8a43
Create Date: 2026-12-22 18:37:05.660001

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '65bdd7b5fb23'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # Existing shares get no expires_at, which means they are accepted
    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_index(op.f('ix_itemshare_invited_by_id'), 'itemshare', ['invited_by_id'], unique=False)
    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')


def downgrade():
    # Without expires_at, an unaccepted invitation would turn into a share
    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
    op.drop_index(op.f('ix_itemshare_invited_by_id'), table_name='itemshare')
    op.drop_column('itemshare', 'invited_by_id')
    op.drop_column('itemshare', 'expires_at')
EOF
alembic upgrade head 2>&1 | grep -i running; alembic check 2>&1 | tail -1

cat > /tmp/edit_tests.py <<'EOF'
from pathlib import Path
p = Path("tests/api/routes/test_item_shares.py")
s = p.read_text()
def sub(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)

sub('''        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"
''', '''        "permission": "edit",
        "status": "pending",
        "expires_at": response.json()["expires_at"],
    }
    assert shares_of(db, item) == {recipient.id: "edit"}
    expires_at = datetime.fromisoformat(response.json()["expires_at"])
    lifetime = expires_at - get_datetime_utc()
    assert timedelta(days=14, minutes=-1) < lifetime <= timedelta(days=14)
''')
sub('''                permission=SharePermission.edit,
            )

    with''', '''                permission=SharePermission.edit,
                invited_by_id=owner_id,
            )[0]

    with''')
sub('''    item_id, user_id = item.id, recipient.id
    workers''', '''    item_id, user_id, owner_id = item.id, recipient.id, item.owner_id
    workers''')
sub('''            "permission": permission,
        }
        for user, permission''', '''            "permission": permission,
            "status": "accepted",
            "expires_at": None,
        }
        for user, permission''')
sub('''shared "{item.title}" with you'
    )''', '''invited you to "{item.title}"'
    )'''
... [13518 more characters]
````
<details><summary>result, 2740 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 65bdd7b5fb23, Add invitation columns to itemshare
No new upgrade operations detected.
39 files left unchanged
All checks passed!
    
        share("view")
        send_email.assert_called_once()
        kwargs = send_email.call_args.kwargs
        assert kwargs["email_to"] == recipient.email
        assert kwargs["subject"] == (
            f'{settings.PROJECT_NAME} - {shared_by} invited you to "{item.title}"'
        )
        expires_at = db.get_one(ItemShare, (item.id, recipient.id)).expires_at
        assert expires_at
        accept_by = f"{expires_at.astimezone(UTC):%d %B %Y at %H:%M} UTC"
        for text in (item.title, shared_by, accept_by, f'href="{settings.FRONTEND_HOST}"'):
>           assert text in kwargs["html_content"]
E           assert '05 January 2027 at 18:38 UTC' in '<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.d...></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>'

tests/api/routes/test_item_shares.py:447: AssertionError
----------------------------- Captured stderr call -----------------------------
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/items/92602458-d057-4163-9409-2f74e600bdd5/shares "HTTP/1.1 200 OK"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/items/92602458-d057-4163-9409-2f74e600bdd5/shares "HTTP/1.1 200 OK"
=========================== short test summary info ============================
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_firs
... [240 more characters]
````
</details>

Only the email test fails, as expected, because the HTML template hasn't been re-exported yet. Exporting it and regenerating the frontend client with the repository's scripts.


**13. Bash** 
````
cd /work/full-stack-fastapi-template && bun run email:export 2>&1 | tail -8; git diff --stat; bash ./scripts/generate-client.sh > /tmp/gen.log 2>&1; echo exit $?; tail -15 /tmp/gen.log; git status --short
````
<details><summary>result, 2411 chars</summary>

````
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  74 ++++++++++-----
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 133 ++++++++++++++++++++++-----
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  30 +++++-
 backend/app/utils.py                         |   5 +-
 backend/tests/api/routes/test_item_shares.py |  27 ++++--
 packages/react-email/emails/item_shared.tsx  |  16 ++--
 9 files changed, 221 insertions(+), 70 deletions(-)
exit 0
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
+ cd ..
+ mv openapi.json frontend/
+ bun run --filter frontend generate-client
frontend generate-client: [90m@hey-api/openapi-ts v0.97.3[39m
frontend generate-client: 
frontend generate-client: [90m[Job 1] [39m⏳ [36mGenerating from 1 input:[39m
frontend generate-client: [90m[Job 1] [39m[36m  [1] [39m./openapi.json
frontend generate-client: [90m[Job 1] [39m[32m✅ Done![39m Your output is in [96m/work/full-stack-fastapi-template/frontend/src/client[39m [90m(4 files in 125ms)[39m
frontend generate-client: Exited with code 0
+ bun run lint
$ bun run --filter frontend lint
frontend lint: Checked 73 files in 38ms. Fixed 1 file.
frontend lint: Exited with code 0
 M backend/app/api/main.py
 M backend/app/api/routes/item_shares.py
 M backend/app/api/routes/items.py
 M backend/app/crud.py
 M backend/app/email-templates/item_shared.html
 M backend/app/models.py
 M backend/app/utils.py
 M backend/tests/api/routes/test_item_shares.py
 M frontend/src/client/index.ts
 M frontend/src/client/sdk.gen.ts
 M frontend/src/client/types.gen.ts
 M packages/react-email/emails/item_shared.tsx
?? backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
?? backend/app/api/routes/invitations.py
?? backend/tests/api/routes/test_invitations.py
````
</details>

Now the full checks, plus a migration round trip with real rows to confirm existing shares survive.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat > /tmp/mig.py <<'EOF'
import sys, uuid
from sqlalchemy import text
from app.core.db import engine

with engine.begin() as c:
    if sys.argv[1] == "seed":
        for n in ("o", "r", "p"):
            c.execute(text("insert into \"user\"(id,email,is_active,is_superuser,hashed_password) values (:i,:e,true,false,'x')"), {"i": uuid.uuid5(uuid.NAMESPACE_DNS, n), "e": f"mig-{n}@example.com"})
        c.execute(text("insert into item(id,title,owner_id) values (:i,'mig',:o)"), {"i": uuid.uuid5(uuid.NAMESPACE_DNS, "item"), "o": uuid.uuid5(uuid.NAMESPACE_DNS, "o")})
        c.execute(text("insert into itemshare(item_id,user_id,permission,created_at) values (:i,:u,'view',now())"), {"i": uuid.uuid5(uuid.NAMESPACE_DNS, "item"), "u": uuid.uuid5(uuid.NAMESPACE_DNS, "r")})
    elif sys.argv[1] == "pending":
        c.execute(text("insert into itemshare(item_id,user_id,permission,created_at,expires_at) values (:i,:u,'view',now(),now()+interval '1 day')"), {"i": uuid.uuid5(uuid.NAMESPACE_DNS, "item"), "u": uuid.uuid5(uuid.NAMESPACE_DNS, "p")})
    elif sys.argv[1] == "clean":
        c.execute(text("delete from \"user\" where email like 'mig-%@example.com'"))
        sys.exit()
    print(sys.argv[1], c.execute(text("select u.email, to_jsonb(s)->>'expires_at' from itemshare s join \"user\" u on u.id=s.user_id where u.email like 'mig-%'")).all())
EOF
export PYTHONPATH=$PWD
q() { "$@" 2>&1 | grep -E "^(seed|pending|show)|Running|Error"; }
q alembic downgrade c7da77eb8a43; q python /tmp/mig.py seed; q alembic upgrade head; q python /tmp/mig.py show; q python /tmp/mig.py pending; q alembic downgrade c7da77eb8a43; q python /tmp/mig.py show; q alembic upgrade head; python /tmp/mig.py clean 2>/dev/null; alembic check 2>&1 | tail -1
unset PYTHONPATH
bash scripts/test.sh 2>&1 | grep -E "passed|failed|item_share|invitations|crud.py|items.py|TOTAL"; bash scripts/lint.sh 2>&1 | tail -8
cd ..; git add -A; git status --short; prek run 2>&1 | tail -20; git status --short
````
<details><summary>result, 4057 chars</summary>

````
INFO  [alembic.runtime.migration] Running downgrade 65bdd7b5fb23 -> c7da77eb8a43, Add invitation columns to itemshare
seed [('mig-r@example.com', None)]
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 65bdd7b5fb23, Add invitation columns to itemshare
show [('mig-r@example.com', None)]
pending [('mig-r@example.com', None), ('mig-p@example.com', '2026-12-23T18:38:46.037781+00:00')]
INFO  [alembic.runtime.migration] Running downgrade 65bdd7b5fb23 -> c7da77eb8a43, Add invitation columns to itemshare
show [('mig-r@example.com', None)]
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 65bdd7b5fb23, Add invitation columns to itemshare
No new upgrade operations detected.
tests/api/routes/test_invitations.py ...................                 [ 15%]
tests/api/routes/test_item_shares.py ..........................          [ 36%]
tests/api/routes/test_items.py ...........                               [ 45%]
tests/api/routes/test_invitations.py: 18 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 2 warnings
tests/api/routes/test_invitations.py: 19 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_items.py: 11 warnings
====================== 122 passed, 176 warnings in 43.09s ======================
app/crud.py                       102      0   100%
app/api/routes/items.py            70      0   100%
app/api/routes/item_shares.py      70      0   100%
app/api/routes/invitations.py      28      0   100%
TOTAL                             766     41    95%
+ mypy app
Success: no issues found in 21 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
21 files already formatted
A  backend/app/alembic/versions/65bdd7b5fb23_add_invitation_columns_to_itemshare.py
M  backend/app/api/main.py
A  backend/app/api/routes/invitations.py
M  backend/app/api/routes/item_shares.py
M  backend/app/api/routes/items.py
M  backend/app/crud.py
M  backend/app/email-templates/item_shared.html
M  backend/app/models.py
M  backend/app/utils.py
A  backend/tests/api/routes/test_invitations.py
M  backend/tests/api/routes/test_item_shares.py
M  frontend/src/client/index.ts
M  frontend/src/client/sdk.gen.ts
M  frontend/src/client/types.gen.ts
M  packages/react-email/emails/item_shared.tsx
check for added large files..............................................Passed
check toml...........................................(no files to check)Ski
... [1557 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template/frontend && bunx tsc -p tsconfig.build.json --noEmit; echo tsc $?; cd ..; git status --short | grep -v '^[AM] ' ; mkdir -p /work/handoff; cat >> /work/handoff/worklog.md <<'EOF'
# Work log: sharing becomes an invitation

- **pytest from the repository root** (minor): ran `pytest` at the root for a baseline; collection failed with missing settings (FIRST_SUPERUSER etc.). Wanted it to run or to say where to run it. Ran it from `backend/`, as the workstation notes say.
- **Frontend dependencies missing** (minor): there was no `node_modules`, although dependencies were described as installed. It is needed to export the email template and generate the client. `bun install --frozen-lockfile` installed them and left the lockfile unchanged.
- **Autogenerated migration** (minor): `alembic revision --autogenerate` produced `sqlmodel.sql.sqltypes.UTCDateTime()` (earlier migration uses `sa.DateTime(timezone=True)`), an unnamed foreign key whose downgrade would fail, and a downgrade that would have turned pending invitations into shares. Rewrote it by hand.
- **No sharing UI** (major, a guess about scope): the frontend has no screen for shares or invitations, yet the email links to the dashboard. The request only describes API endpoints, so I built no UI. The invited person cannot accept from the web app.
EOF
git commit -q -F - <<'EOF'
✨ Make sharing an item an invitation

Sharing an item now creates an invitation that grants no access until the
invited user accepts it, and that lapses after 14 days.

- Add GET /invitations/ and POST /invitations/{item_id}/accept and /decline
- Add `status` and `expires_at` to the share responses
- Add itemshare.expires_at (empty means accepted) and invited_by_id;
  existing shares stay accepted. Downgrading deletes unaccepted invitations
- Reword the email as an invitation with its deadline
EOF
git status --short; git log --oneline | head -2
````
<details><summary>result, 73 chars</summary>

````
tsc 0
44b8304 ✨ Make sharing an item an invitation
011cac1 Initial commit
````
</details>

Sharing is now an invitation: the invited person gets no access until they accept, and invitations lapse after 14 days. It's committed as one commit (`44b8304`).

**Before you release this:** people can only accept through the API. The web app has no screens for sharing or invitations, and you didn't ask for any, so I built none. The email's button still opens the dashboard, where the invited person finds nothing to accept. You'll probably want an invitations page, or a client that calls these endpoints, before real users get these emails.

**What I built**
- `GET /invitations/`, `POST /invitations/{item_id}/accept` and `POST /invitations/{item_id}/decline`.
- `status` and `expires_at` in the share responses.
- A reworded email with the acceptance deadline in UTC.
- A database migration that leaves everything shared today as accepted.
- A regenerated frontend client and email template.

**What I decided for you**
- **Inviting again while pending:** it updates the permission but keeps the original deadline and sends no second email. To resend, withdraw the invitation and invite again.
- **Withdrawing and leaving:** the owner withdraws with the same `DELETE` as ending a share. An invited person uses decline, not that `DELETE`.
- **Lapsed invitations:** they don't appear in the owner's list, and deleting one returns 404.
- **Who `invited_by` names:** whoever sent it, which can be a superuser. If that account has since been deleted, it shows the owner.
- **Superusers:** they can already see every item, so an invitation doesn't restrict that.

**Deploying**
- Don't leave old and new application versions running side by side. The old code would treat a pending invitation as a granted share.
- Rolling back the migration deletes unaccepted invitations, so they don't turn into shares.

**Checks**

| Check | Result |
|---|---|
| Backend tests (`scripts/test.sh`) | 122 passed; the changed route files and `crud.py` are fully covered |
| `mypy`, `ty`, `ruff check`, `ruff format --check` | passed |
| `alembic check` | no differences from the models |
| Migration downgrade and upgrade with test rows | the existing share stayed; the pending invitation was removed on downgrade |
| `prek run` on the committed files | all applicable hooks passed |
| Frontend TypeScript check | passed |

I didn't run the Playwright browser tests, and I didn't send or preview a real email. The work log is at `/work/handoff/worklog.md`.
