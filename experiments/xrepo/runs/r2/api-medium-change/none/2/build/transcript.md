# 2 / build


**1. Bash** 
````
git log --oneline | head -8 && git status && ls && ls backend backend/app backend/app/* backend/tests backend/tests/* frontend frontend/src /work/handoff; cat CLAUDE.md AGENTS.md CONTRIBUTING.md 2>/dev/null | head -80
````
<details><summary>result, 4779 chars</summary>

````
8106920 Initial commit
On branch main
nothing to commit, working tree clean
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

frontend:
Dockerfile.playwright
README.md
biome.json
components.json
index.html
openapi-ts.config.ts
package.json
playwright.config.ts
public
src
tests
tsconfig.build.json
tsconfig.json
tsconfig.node.json
vite.config.ts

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
# Contributing

Thank you for your interest in contributing to the Full Stack FastAPI Template! 🙇

## Discussions First

For **big changes** (new features, architectural changes, significant refactoring), please start by opening a [GitHub Discussion](https://github.com/fastapi/full-stack-fastapi-template/discussions) first. This allows the community and maintainers to provide feedback on the approach before you invest significant time in implementation.

For small, straightforward changes, you can go directly to a Pull Request without starting a discussion first. This includes:

- Typos and grammatical fixes
- Small reproducible bug fixes
- Fixing lint warnings or type errors
- Minor code improvements (e.g., removing unused code)

Note that PRs from non-team members are not allowed to modify `pyproject.toml` or `uv.lock`, to prevent supply chain risk.
If you would like to add a new de
... [2279 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/models.py app/crud.py app/utils.py; cat app/api/main.py app/api/deps.py; ls app/api/routes app/alembic/versions tests/api/routes; 
````
<details><summary>result, 17128 chars</summary>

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
... [14628 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template && cat development.md | head -250; cat backend/README.md; cat backend/pyproject.toml pyproject.toml package.json; ls scripts hooks backend/scripts; cat .pre-commit-config.yaml
````
<details><summary>result, 15410 chars</summary>

````
# FastAPI Project - Development

## Local Development

For local development, run PostgreSQL and Mailpit with Docker Compose, and run the FastAPI and Vite development servers locally.

Start the supporting services:

```bash
docker compose up -d db mailpit
```

Then, from the `backend` directory, install the dependencies and prepare the database:

```bash
uv sync
uv run bash scripts/prestart.sh
```

Start the FastAPI development server:

```bash
uv run fastapi dev
```

In another terminal, from the project root, install the frontend dependencies and start the Vite development server:

```bash
bun install
bun run dev
```

Now you can open these URLs:

Frontend development server: <http://localhost:5173>

Backend API: <http://localhost:8000>

Automatic interactive API documentation with Swagger UI: <http://localhost:8000/docs>

Mailpit: <http://localhost:8025>

The frontend development server uses the backend at `http://localhost:8000`, as configured in `frontend/.env`.

### Frontend Served by FastAPI

Build the frontend from the `frontend` directory:

```bash
bun run build
```

The build is written to `backend/app/frontend` and served by FastAPI at <http://localhost:8000>. Rebuild the frontend after making frontend changes.

## Full Stack with Docker Compose

To run the backend and built frontend in Docker Compose:

```bash
docker compose run --rm backend bash scripts/prestart.sh
docker compose watch
```

Now you can open these URLs:

Application, with the frontend and API served by FastAPI: <http://localhost:8000>

Automatic interactive API documentation with Swagger UI: <http://localhost:8000/docs>

Adminer, database web administration: <http://localhost:8080>

Traefik UI, to see how the routes are being handled by the proxy: <http://localhost:8090>

Mailpit: <http://localhost:8025>

Stop a locally running FastAPI server before starting the Compose backend because both use port `8000`.

**Note**: The first time you start the stack, it might take a minute for all the services to be ready. To monitor it, use `docker compose logs`, or `docker compose logs backend` for the backend service.

## Mailpit

[Mailpit](https://mailpit.axllent.org) captures emails sent during local development instead of delivering them. The local backend connects to it at `localhost:1025`, and the Compose backend connects to the `mailpit` service. Captured emails are available at <http://localhost:8025>.

## Docker Compose Files and Environment Variables

The main `compose.yml` file
... [12910 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/api/routes/item_shares.py app/api/routes/items.py app/api/routes/users.py; cat app/alembic/versions/c7da77eb8a43_add_itemshare_table.py
````
<details><summary>result, 17350 chars</summary>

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
... [14850 more characters]
````
</details>

**5. Bash** 
````
cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/*.py scripts/*.sh
````
<details><summary>result, 2205 chars</summary>

````
<persisted-output>
Output too large (34.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/9cbad6a0-6858-4d2a-bc4f-47abeed833d3/tool-results/b40t3h1fj.txt

Preview (start and end):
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
[… 32.2KB omitted …]
        if not user.id:
            raise Exception("User id not set")
        user = crud.update_user(session=db, db_user=user, user_in=user_in_update)

    return user_authentication_headers(client=client, email=email, password=password)
import random
import string

from fastapi.testclient import TestClient

from app.core.config import settings


def random_lower_string() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=32))


def random_email() -> str:
    return f"{random_lower_string()}@{random_lower_string()}.com"


def get_superuser_token_headers(client: TestClient) -> dict[str, str]:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    a_token = tokens["access_token"]
    headers = {"Authorization": f"Bearer {a_token}"}
    return headers
#!/bin/sh -e
set -x

ruff check app scripts --fix
ruff format app scripts
#!/usr/bin/env bash

set -e
set -x

mypy app
ty check app
ruff check app
ruff format app --check
#! /usr/bin/env bash

set -e
set -x

# Run migrations
alembic upgrade head

# Create initial data in DB
python app/initial_data.py
#!/usr/bin/env bash

set -e
set -x

FASTAPI_ENV=development coverage run -m pytest tests/
coverage report
coverage html --title "${@-coverage}"
#! /usr/bin/env bash
set -e
set -x

bash scripts/test.sh "$@"
</persisted-output>
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template && ls packages/react-email packages/react-email/*; cat packages/react-email/emails/item-shared.tsx packages/react-email/package.json; cat backend/app/email-templates/item_shared.html; cat scripts/generate-client.sh; ls frontend/src/client frontend/src/components/* frontend/src/routes frontend/src/routes/*; ls -d node_modules frontend/node_modules packages/react-email/node_modules; which bun node npm; grep -rn -i "share" frontend/src --include=*.tsx --include=*.ts frontend/tests -l
````
<details><summary>result, 9155 chars</summary>

````
packages/react-email/biome.json
packages/react-email/package.json
packages/react-email/tsconfig.json

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui

packages/react-email/emails:
item_shared.tsx
new_account.tsx
reset_password.tsx
test_email.tsx

packages/react-email/ui:
Button.tsx
Callout.tsx
Heading.tsx
Layout.tsx
Link.tsx
cat: packages/react-email/emails/item-shared.tsx: No such file or directory
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - Item shared with you</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">An item was shared with you on {{ project_name }}<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSp
... [6655 more characters]
````
</details>

**7. Bash** 
````
cat tests/api/routes/test_item_shares.py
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

**8. Bash** 
````
cat tests/api/routes/test_items_sharing.py tests/conftest.py tests/utils/{item,user}.py
````
<details><summary>result, 16819 chars</summary>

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
... [14319 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template && cat packages/react-email/emails/item_shared.tsx; ls ~/.bun/install/cache | head; ls ~/.bun/install/cache | wc -l; grep -n -i share release-notes.md README.md development.md | head; cat frontend/package.json; cat .gitignore frontend/.gitignore; ls -a . backend/app/frontend; grep -rn "shares\|scope" frontend/src --include=*.tsx --include=*.ts --include=*.gen.ts | grep -v "scopes\b" | head -40
````
<details><summary>result, 4983 chars</summary>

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
483
development.md:86:The main `compose.yml` file contains the configuration shared by the whole stack. Docker Compose loads it automatically.
{
  "name": "frontend",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -p tsconfig.build.json && vite build",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "preview": "vite preview",
    "generate-client": "openapi-ts",
    "test": "bunx playwright test",
    "test:ui": "bunx playwright test --ui"
  },
  "dependencies": {
    "@hookform/resolvers": "^7.0.9",
    "@radix-ui/react-avatar": "^1.3.1",
    "@radix-ui/react-checkbox": "^1.4.1",
    "@radix-ui/react-dialog": "^1.3.1",
    "@radix-ui/react
... [2483 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend && pytest -q 2>&1 | tail -5; alembic check 2>&1 | tail -3; grep -c -i share ../frontend/src/client/*.gen.ts; cd ..; bun install --frozen-lockfile 2>&1 | tail -8; git status --short
````
<details><summary>result, 804 chars</summary>

````
  /work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
    decoded = self.decode_complete(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
103 passed, 140 warnings in 18.17s
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
../frontend/src/client/client.gen.ts:0
../frontend/src/client/sdk.gen.ts:0
../frontend/src/client/types.gen.ts:0
[0.03ms] ".env"
bun install v1.4.4 (38afee6c8)

437 packages installed [420.00ms]
````
</details>

Baseline is green (103 tests) and the frontend tooling installs. Next I'm checking whether the generated client is already stale, then writing the model and migration.


**11. Bash** 
````
bash scripts/generate-client.sh 2>&1 | tail -15; git status --short; git diff --stat; bun run email:export 2>&1 | tail -8; git status --short; git diff --stat
````
<details><summary>result, 1876 chars</summary>

````
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
+ cd ..
+ mv openapi.json frontend/
+ bun run --filter frontend generate-client
frontend generate-client: [90m@hey-api/openapi-ts v0.97.3[39m
frontend generate-client: 
frontend generate-client: [90m[Job 1] [39m⏳ [36mGenerating from 1 input:[39m
frontend generate-client: [90m[Job 1] [39m[36m  [1] [39m./openapi.json
frontend generate-client: [90m[Job 1] [39m[32m✅ Done![39m Your output is in [96m/work/full-stack-fastapi-template/frontend/src/client[39m [90m(4 files in 145ms)[39m
frontend generate-client: Exited with code 0
+ bun run lint
$ bun run --filter frontend lint
frontend lint: Checked 73 files in 43ms. Fixed 1 file.
frontend lint: Exited with code 0
 M frontend/src/client/index.ts
 M frontend/src/client/sdk.gen.ts
 M frontend/src/client/types.gen.ts
 frontend/src/client/index.ts     |   2 +-
 frontend/src/client/sdk.gen.ts   |  51 +++++++++++-
 frontend/src/client/types.gen.ts | 162 +++++++++++++++++++++++++++++++++++++++
 3 files changed, 213 insertions(+), 2 deletions(-)
emails export: ✔ Copying static files
emails export: email-templates
emails export: ├── item_shared.html
emails export: ├── new_account.html
emails export: ├── reset_password.html
emails export: └── test_email.html
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
 M frontend/src/client/index.ts
 M frontend/src/client/sdk.gen.ts
 M frontend/src/client/types.gen.ts
 frontend/src/client/index.ts     |   2 +-
 frontend/src/client/sdk.gen.ts   |  51 +++++++++++-
 frontend/src/client/types.gen.ts | 162 +++++++++++++++++++++++++++++++++++++++
 3 files changed, 213 insertions(+), 2 deletions(-)
````
</details>

**12. Bash** 
````
cat > /work/handoff/worklog.md 2>/dev/null <<'EOF' || echo FAIL
# Work log

- **Generated client was already stale** (minor). Ran `scripts/generate-client.sh` before changing anything, expecting no diff. It added the existing share endpoints (3 files). Wanted a clean baseline. Kept the regenerated client, so the commit also contains client code for the earlier sharing feature.
- **node_modules missing** (minor). The brief said dependencies are installed, but there was no `node_modules`, which client generation and email export need. Ran `bun install --frozen-lockfile`; it succeeded.
EOF
python - <<'EOF'
import re
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)==count,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
M='backend/app/models.py'
sub(M,'''class ItemShare(SQLModel, table=True):''','''class ShareStatus(StrEnum):
    pending = "pending"
    accepted = "accepted"


# A share is an invitation until the recipient accepts it
class ItemShare(SQLModel, table=True):''')
sub(M,'''    created_at: datetime = Field(default_factory=get_datetime_utc)


# Properties to receive when''','''    created_at: datetime = Field(default_factory=get_datetime_utc)
    # Until when a pending invitation can be accepted, None once accepted
    expires_at: datetime | None = None
    # Who sent the invitation, None for shares older than invitations
    invited_by_id: uuid.UUID | None = Field(
        default=None, foreign_key="user.id", ondelete="SET NULL"
    )


# Properties to receive when''')
sub(M,'''    permission: SharePermission


class ItemSharesPublic''','''    permission: SharePermission
    status: ShareStatus
    expires_at: datetime | None


class ItemSharesPublic''')
sub(M,'''# Properties to return via API, id is always required
class ItemPublic(ItemBase):''','''# An open invitation, as seen by the invited user
class InvitationPublic(SQLModel):
    item_id: uuid.UUID
    item_title: str
    permission: SharePermission
    invited_by: EmailStr
    expires_at: datetime


class InvitationsPublic(SQLModel):
    data: list[InvitationPublic]
    count: int


# Properties to return via API, id is always required
class ItemPublic(ItemBase):''')

C='backend/app/crud.py'
sub(C,'''from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, select, update
''','''from collections.abc import Sequence
from datetime import datetime, timedelta
from typing import Any

from sqlalchemy import ColumnElement
from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, delete, or_, select, update
''')
sub(C,'''def _item_access(''','''INVITATION_VALID_FOR = timedelta(days=14)


# Only an accepted share gives access
def is_accepted_share() -> ColumnElement[bool]:
    return col(ItemShare.expires_at).is_(None)


# An invitation that can still be accepted
def is_open_invitation(now: datetime) -> ColumnElement[bool]:
    return col(ItemS
... [12958 more characters]
````
<details><summary>result, 1958 chars</summary>

````
INFO  [alembic.autogenerate.compare.tables] Detected added column 'itemshare.invited_by_id'
INFO  [alembic.autogenerate.compare.constraints] Detected added foreign key (invited_by_id)(id) on table itemshare
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/alembic/autogenerate/render.py:488: UserWarning: Autogenerate rendered a drop_constraint() directive for an unnamed constraint on table 'itemshare'; the migration will fail unless a constraint name is added to the directive.  Consider using a naming convention so that constraint names are known ahead of time.
  util.warn(
Generating /work/full-stack-fastapi-template/backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py ...  done
"""Add invitation fields to itemshare

Revision ID: 765df71adb4b
Revises: c7da77eb8a43
Create Date: 2026-12-22 17:21:50.900425

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '765df71adb4b'
down_revision = 'c7da77eb8a43'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('itemshare', sa.Column('expires_at', sqlmodel.sql.sqltypes.UTCDateTime(), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_foreign_key(None, 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    # WARNING: constraint name is None; this directive will fail as
    # rendered.  Add a name, or use a naming convention; see
    # https://alembic.sqlalchemy.org/en/latest/naming.html
    op.drop_constraint(None, 'itemshare', type_='foreignkey')
    op.drop_column('itemshare', 'invited_by_id')
    op.drop_column('itemshare', 'expires_at')
    # ### end Alembic commands ###
````
</details>

**13. Bash** 
````
f=$(ls app/alembic/versions/765df71adb4b_*.py) && python - "$f" <<'EOF'
import sys
p=sys.argv[1]; s=open(p).read()
s=s[:s.index('def upgrade')]
s=s.replace('import sqlmodel.sql.sqltypes\n','')
s+='''def upgrade():
    # Existing shares get NULL in expires_at, which means accepted
    op.add_column('itemshare', sa.Column('expires_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('itemshare', sa.Column('invited_by_id', sa.Uuid(), nullable=True))
    op.create_foreign_key('itemshare_invited_by_id_fkey', 'itemshare', 'user', ['invited_by_id'], ['id'], ondelete='SET NULL')


def downgrade():
    # Without expires_at an unanswered invitation would turn into access
    op.execute('DELETE FROM itemshare WHERE expires_at IS NOT NULL')
    op.drop_constraint('itemshare_invited_by_id_fkey', 'itemshare', type_='foreignkey')
    op.drop_column('itemshare', 'invited_by_id')
    op.drop_column('itemshare', 'expires_at')
'''
open(p,'w').write(s)
EOF
alembic upgrade head 2>&1 | tail -2; alembic check 2>&1 | tail -1; alembic downgrade -1 2>&1 | tail -1; alembic upgrade head 2>&1 | tail -1; alembic check 2>&1 | tail -1; pytest -q 2>&1 | grep -E "FAILED|passed|Error" | head -30
````
<details><summary>result, 1681 chars</summary>

````
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 765df71adb4b, Add invitation fields to itemshare
No new upgrade operations detected.
INFO  [alembic.runtime.migration] Running downgrade 765df71adb4b -> c7da77eb8a43, Add invitation fields to itemshare
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 765df71adb4b, Add invitation fields to itemshare
No new upgrade operations detected.
E       AssertionError: assert {'item_id': '...: 'edit', ...} == {'item_id': '...sion': 'edit'}
tests/api/routes/test_item_shares.py:100: AssertionError
E           TypeError: set_item_share() missing 1 required keyword-only argument: 'invited_by_id'
tests/api/routes/test_item_shares.py:183: TypeError
E           AssertionError: assert {'data': [{'i...], 'count': 2} == {'data': [{'i...], 'count': 2}
tests/api/routes/test_item_shares.py:280: AssertionError
tests/api/routes/test_item_shares.py:436: AssertionError
tests/api/routes/test_item_shares.py:436: AssertionError
tests/api/routes/test_item_shares.py:468: AssertionError
FAILED tests/api/routes/test_item_shares.py::test_create_share - AssertionErr...
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
FAILED tests/api/routes/test_item_shares.py::test_read_shares - AssertionErro...
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
6 failed, 97 passed, 139 warnings in 28.81s
````
</details>

Those six failures are the intended behaviour changes (new response fields, subject line, signature). Updating them and writing the invitation tests.


**14. Bash** 
````
python - <<'EOF'
def sub(p, old, new, count=1):
    s=open(p).read(); assert s.count(old)==count,(p,old,s.count(old)); open(p,'w').write(s.replace(old,new))
P='tests/api/routes/test_item_shares.py'
sub(P,'from datetime import timedelta\n','from datetime import datetime, timedelta\n')
sub(P,'''    assert response.json() == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 200
    assert read.json()["access"] == "edit"''','''    content = response.json()
    expires_at = datetime.fromisoformat(content.pop("expires_at"))
    valid_for = expires_at - get_datetime_utc()
    assert timedelta(days=13, hours=23) < valid_for <= timedelta(days=14)
    assert content == {
        "item_id": str(item.id),
        "user_id": str(recipient.id),
        "email": recipient.email,
        "permission": "edit",
        "status": "pending",
    }
    assert shares_of(db, item) == {recipient.id: "edit"}

    read = client.get(f"{ITEMS}/{item.id}", headers=headers_for(client, db, recipient))
    assert read.status_code == 403''')
sub(P,'''    item, _ = make_item(db)
    recipient = make_user(db)
    item_id, user_id = item.id, recipient.id''','''    item, owner = make_item(db)
    recipient = make_user(db)
    item_id, user_id, owner_id = item.id, recipient.id, owner.id''')
sub(P,'''    def share(_: int) -> bool:''','''    def share(_: int) -> tuple[bool, datetime | None]:''')
sub(P,'''                permission=SharePermission.edit,
            )
''','''                permission=SharePermission.edit,
                invited_by_id=owner_id,
            )
''')
sub(P,'''    assert results.count(True) == 1
''','''    assert [is_new for is_new, _ in results].count(True) == 1
    assert len({expires_at for _, expires_at in results}) == 1
''')
sub(P,'''            "permission": permission,
        }
        for user''','''            "permission": permission,
            "status": "accepted",
            "expires_at": None,
        }
        for user''')
sub(P,'shared "{item.title}" with you\'\n    )','invited you to "{item.title}"\'\n    )')
sub(P,'''        'shared "<b>Tea</b> & biscuits" with you'
''','''        'invited you to "<b>Tea</b> & biscuits"'
''')
EOF
cat > tests/api/routes/test_invitations.py <<'EOF'
import uuid
from collections.abc import Generator
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from threading import Barrier
from typing import Any
from unittest.mock import MagicMock, patch

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.core.db import engine
from app.models import Item, ItemShare, SharePermission, User, get_datetime_utc
from test
... [12046 more characters]
````
<details><summary>result, 2356 chars</summary>

````
E       assert 'invited' in '<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.d...></tbody></table></td></tr></tbody></table></td></tr></tbody></table></td></tr></tbody></table><!--/$--></body></html>'
tests/api/routes/test_invitations.py:327: AssertionError
FAILED tests/api/routes/test_invitations.py::test_invitation_email_says_until_when
1 failed, 120 passed, 174 warnings in 33.77s
emails export: [32m√[39m Successfully exported emails
emails export: Exited with code 0
0
emails lint: Checked 12 files in 9ms. No fixes applied.
emails lint: Exited with code 0
+ mypy app
Success: no issues found in 21 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
21 files already formatted
warning: No Python files found under the given path(s)
All checks passed!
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
?? backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
?? backend/app/api/routes/invitations.py
?? backend/tests/api/routes/test_invitations.py
 backend/app/api/main.py                      |   3 +-
 backend/app/api/routes/item_shares.py        |  76 ++++---
 backend/app/api/routes/items.py              |   1 +
 backend/app/crud.py                          | 107 ++++++++--
 backend/app/email-templates/item_shared.html |   2 +-
 backend/app/models.py                        |  28 +++
 backend/app/utils.py                         |   6 +-
 backend/tests/api/routes/test_item_shares.py |  28 ++-
 frontend/src/client/index.ts                 |   4 +-
 frontend/src/client/sdk.gen.ts               |  96 ++++++++-
 frontend/src/client/types.gen.ts             | 303 +++++++++++++++++++++++++++
 packages/react-email/emails/item_shared.tsx  |  16 +-
 12 files changed, 611 insertions(+), 59 deletions(-)
[This command modified 1 file you've previously read: tests/api/routes/test_item_shares.py. Call Read before editing.]
````
</details>

**15. Bash** 
````
bash scripts/test.sh 2>&1 | grep -E "passed|failed|invitations|item_shares|crud.py|TOTAL"; rm -rf htmlcov .coverage
(cd ../frontend && bunx tsc -p tsconfig.build.json --noEmit; echo tsc=$?)
cat > /tmp/mig.py <<'EOF'
import subprocess, uuid
from sqlalchemy import text
from app.core.db import engine
def alembic(*a): subprocess.run(["alembic", *a], check=True, capture_output=True)
u, v, i = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
alembic("downgrade", "c7da77eb8a43")
with engine.begin() as c:
    for x in (u, v):
        c.execute(text('insert into "user"(id,email,is_active,is_superuser,hashed_password) values (:i,:e,true,false,\'x\')'), {"i": x, "e": f"{x}@example.com"})
    c.execute(text("insert into item(id,title,owner_id) values (:i,'t',:o)"), {"i": i, "o": u})
    c.execute(text("insert into itemshare values (:i,:u,'view',now())"), {"i": i, "u": v})
alembic("upgrade", "head")
with engine.begin() as c:
    print("after upgrade", c.execute(text("select expires_at, invited_by_id from itemshare where item_id=:i"), {"i": i}).all())
    c.execute(text("update itemshare set expires_at=now()+interval '1 day' where item_id=:i"), {"i": i})
alembic("downgrade", "-1")
with engine.begin() as c:
    print("pending after downgrade", c.execute(text("select count(*) from itemshare where item_id=:i"), {"i": i}).scalar())
    c.execute(text('delete from "user" where id in (:u,:v)'), {"u": u, "v": v})
alembic("upgrade", "head"); alembic("check"); print("ok")
EOF
PYTHONPATH=. python /tmp/mig.py 2>&1 | grep -v Warn | grep -v warn; git -C .. status --short
````

**16. Bash** 
````
cd /work/full-stack-fastapi-template && git diff backend/app/crud.py backend/app/utils.py backend/app/api; which prek typos; ls .venv/bin/prek
````
<details><summary>result, 1304 chars</summary>

````
tests/api/routes/test_invitations.py ..................                  [ 14%]
tests/api/routes/test_item_shares.py ..........................          [ 36%]
tests/api/routes/test_invitations.py: 17 warnings
tests/api/routes/test_item_shares.py: 25 warnings
tests/api/routes/test_invitations.py: 18 warnings
tests/api/routes/test_item_shares.py: 25 warnings
====================== 121 passed, 174 warnings in 33.30s ======================
app/crud.py                       104      0   100%
app/api/routes/item_shares.py      71      0   100%
app/api/routes/invitations.py      29      0   100%
TOTAL                             771     41    95%
tsc=0
after upgrade [(None, None)]
pending after downgrade 0
ok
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
?? backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
?? backend/app/api/routes/invitations.py
?? backend/tests/api/routes/test_invitations.py
````
</details>
<details><summary>result, 14083 chars</summary>

````
diff --git a/backend/app/api/main.py b/backend/app/api/main.py
index 79b468f..6cdd0af 100644
--- a/backend/app/api/main.py
+++ b/backend/app/api/main.py
@@ -1,6 +1,6 @@
 from fastapi import APIRouter
 
-from app.api.routes import item_shares, items, login, private, users, utils
+from app.api.routes import invitations, item_shares, items, login, private, users, utils
 from app.core.config import settings
 
 api_router = APIRouter()
@@ -9,6 +9,7 @@ api_router.include_router(users.router)
 api_router.include_router(utils.router)
 api_router.include_router(items.router)
 api_router.include_router(item_shares.router)
+api_router.include_router(invitations.router)
 
 
 if settings.FASTAPI_ENV == "development":
diff --git a/backend/app/api/routes/item_shares.py b/backend/app/api/routes/item_shares.py
index e5b81fe..70978c2 100644
--- a/backend/app/api/routes/item_shares.py
+++ b/backend/app/api/routes/item_shares.py
@@ -1,5 +1,6 @@
 import logging
 import uuid
+from datetime import datetime
 from typing import Any
 
 from fastapi import APIRouter, BackgroundTasks, HTTPException
@@ -16,7 +17,9 @@ from app.models import (
     ItemSharePublic,
     ItemSharesPublic,
     Message,
+    ShareStatus,
     User,
+    get_datetime_utc,
 )
 from app.utils import generate_item_shared_email, send_email
 
@@ -35,13 +38,22 @@ def get_item_and_access(
     return item, access
 
 
-def send_item_shared_email(*, email_to: str, item_title: str, shared_by: str) -> None:
+def share_status(expires_at: datetime | None) -> ShareStatus:
+    return ShareStatus.accepted if expires_at is None else ShareStatus.pending
+
+
+def send_item_shared_email(
+    *, email_to: str, item_title: str, shared_by: str, expires_at: datetime
+) -> None:
     """
-    Send the share notification. Runs in the background and never raises.
+    Send the invitation email. Runs in the background and never raises.
     """
     try:
         email_data = generate_item_shared_email(
-            email_to=email_to, item_title=item_title, shared_by=shared_by
+            email_to=email_to,
+            item_title=item_title,
+            shared_by=shared_by,
+            expires_at=expires_at,
         )
         send_email(
             email_to=email_to,
@@ -62,7 +74,7 @@ def create_item_share(
     background_tasks: BackgroundTasks,
 ) -> Any:
     """
-    Share an item with a user, or change the permission of an existing share.
+    Invite a user to an item, or change the permission of an existing share.
   
... [11583 more characters]
````
</details>

**17. Bash** 
````
git add -A && timeout 300 prek run 2>&1 | tail -30; git status --short
````
<details><summary>result, 2281 chars</summary>

````
check for added large files..............................................Passed
check toml...........................................(no files to check)Skipped
check yaml...........................................(no files to check)Skipped
fix end of files.........................................................Passed
trim trailing whitespace.................................................Passed
typos....................................................................Passed
biome check..............................................................Passed
ruff check...............................................................Failed
- hook id: local-ruff-check
- exit code: 1

  warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
  ARG001 Unused function argument: `db`
     --> backend/tests/api/routes/test_invitations.py:157:60
      |
  156 | def test_invited_by_is_the_sharer(
  157 |     setup: Setup, superuser_token_headers: dict[str, str], db: Session
      |                                                            ^^
  158 | ) -> None:
  159 |     response = setup.client.post(
      |

  Found 1 error.
ruff format..............................................................Passed
mypy check...............................................................Passed
ty check.................................................................Passed
Generate Frontend SDK....................................................Passed
add date to latest release header....................(no files to check)Skipped
zizmor...............................................(no files to check)Skipped
A  backend/app/alembic/versions/765df71adb4b_add_invitation_fields_to_itemshare.py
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
````
</details>

**18. Bash** 
````
python - <<'EOF'
p='backend/tests/api/routes/test_invitations.py'
s=open(p).read()
s=s.replace('''def test_invited_by_is_the_sharer(
    setup: Setup, superuser_token_headers: dict[str, str], db: Session
) -> None:''','''def test_invited_by_is_the_sharer(
    setup: Setup, superuser_token_headers: dict[str, str]
) -> None:''')
open(p,'w').write(s)
EOF
git add -A && timeout 300 prek run 2>&1 | grep -E "Failed|ARG|error" ; (cd backend && pytest -q 2>&1 | tail -1 && alembic check 2>&1 | tail -1); git add -A
git commit -q -F - <<'EOF'
Make sharing an item an invitation

Sharing now creates a pending invitation that gives no access until the
invited user accepts it. It lapses after 14 days; lapsed and declined
invitations count as never sent.

- ItemShare gets expires_at (NULL once accepted) and invited_by_id;
  existing shares stay accepted. Downgrading removes pending invitations.
- New endpoints under /invitations to list, accept and decline.
- Share responses include status and expires_at.
- The email is now an invitation and says until when it can be accepted.
- Regenerate the frontend client, which also picks up the share endpoints
  it was missing.
EOF
git status --short; git log --oneline | head -2; cat /work/handoff/worklog.md
````
<details><summary>result, 662 chars</summary>

````
121 passed, 174 warnings in 31.29s
No new upgrade operations detected.
75249eb Make sharing an item an invitation
8106920 Initial commit
# Work log

- **Generated client was already stale** (minor). Ran `scripts/generate-client.sh` before changing anything, expecting no diff. It added the existing share endpoints (3 files). Wanted a clean baseline. Kept the regenerated client, so the commit also contains client code for the earlier sharing feature.
- **node_modules missing** (minor). The brief said dependencies are installed, but there was no `node_modules`, which client generation and email export need. Ran `bun install --frozen-lockfile`; it succeeded.
````
</details>

**19. Bash** 
````
cat >> /work/handoff/worklog.md <<'EOF'
- **Guesses where the request was silent** (minor; logged together after implementing, not one by one as they came up). Re-sharing while pending changes the permission but keeps the expiry and sends no email. `invited_by` is whoever created the invitation (may be a superuser), falling back to the owner if that account is deleted. Invited superusers keep the access their role already gives. A downgrade of the migration deletes pending invitations.
- **No web screen for invitations** (major). The email links to the dashboard, but the frontend has no sharing or invitation UI. The request only named API endpoints, so I built no screen. Invited people can currently answer only through the API.
EOF
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

Sharing is now an invitation: the invited person has no access until they accept it. It's committed as one commit (`75249eb`).

**Before you release:** the web app has no screen for invitations. You asked for API endpoints, so that's what I built, but invited people can currently accept or decline only through the API. The email says "Sign in to accept or decline it" and links to the dashboard, where they can't do either. I'd build that screen, or hold the release until it exists.

**What changed**
- Sharing creates a pending invitation that lapses after 14 days. Share responses now include `status` and `expires_at`.
- New endpoints: `GET /invitations/`, and `POST /invitations/{item_id}/accept` and `/decline`.
- Lapsed and declined invitations behave as if never sent, and the owner can withdraw a pending one.
- The email now says it's an invitation and gives the deadline in UTC.
- The migration leaves all existing shares accepted.

**Decisions I made for you**
- **Sharing again while pending:** it changes the permission but keeps the original deadline and sends no second email.
- **`invited_by`:** it names whoever sent the invitation, which may be an administrator. If that account is later deleted, it shows the item's owner.
- **Invited administrators:** they keep the access their role already gives them.
- **Rolling back the migration:** this deletes pending invitations, because the old code would treat them as granted access.

**Checks**

| Check | Result |
|---|---|
| `pytest` | 121 passed (103 before the change), with warnings |
| `mypy app`, `ty check`, `ruff check`, `ruff format` | passed |
| `alembic check` | no differences |
| Migration up and down with an existing share | it stayed accepted; rollback removed a pending one |
| Frontend type check, email package lint | passed |
| Pre-commit hooks (`prek`) | one unused test argument, which I fixed; no failures on the rerun |

I didn't run the Playwright browser tests or send a real email.

**Also in the commit:** the generated frontend client was already out of date and missing the earlier share endpoints. Regenerating it added those too, so that part of the diff is larger than this feature. The work log is in `/work/handoff/worklog.md`.
