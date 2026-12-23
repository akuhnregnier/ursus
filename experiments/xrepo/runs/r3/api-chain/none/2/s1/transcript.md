# 2 / s1


**1. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline|head -5; git status --short; ls . backend backend/app backend/app/* backend/tests backend/tests/*; cat CLAUDE.md AGENTS.md backend/README.md; ls /work/handoff
````
<details><summary>result, 6330 chars</summary>

````
a9061d1 Initial commit
backend/app/__init__.py
backend/app/crud.py
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/tests/__init__.py
backend/tests/conftest.py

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
uv.lock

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
cat: CLAUDE.md: No such file or directory
cat: AGENTS.md: No such file or directory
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

The API is available at `http://localhost:8000`, with automatic interactive docs at `http://localhost:8000/docs`.

## General Workflow

Run backend commands from `./backend/` with `uv run`. Make sure your editor uses the Python interpreter at `.venv/bin/python` in the project root.

Modify or add SQLModel models for data and SQL tables in `./backend/app/models.py`, API endpoints in `./backend/app/api/`, CRUD (Create, Read, Update, Delete) utils in `./backend/app/crud.py`.

## VS Code

There are already configurations in place to run the backend through the VS Code debugger, so that you can use breakpoints, pause and explore variables, etc.

The s
... [3830 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/api/main.py app/api/deps.py; cat app/api/routes/*.py
````
<details><summary>result, 2233 chars</summary>

````
<persisted-output>
Output too large (33.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tool-results/bprr4ep9w.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py app/main.py app/core/config.py; cat app/email-templates/item_shared.html | grep -n '{{'; cat tests/conftest.py tests/utils/*.py pyproject.toml scripts/*.sh; ls app/alembic/versions tests/api/routes
````
<details><summary>result, 21702 chars</summary>

````
import html
import logging
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import emails
import jwt
from jinja2 import Template
from jwt.exceptions import InvalidTokenError

from app.core import security
from app.core.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class EmailData:
    html_content: str
    subject: str


def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    template_str = (
        Path(__file__).parent / "email-templates" / template_name
    ).read_text()
    template: Template = Template(template_str)
    html_content = template.render(context)
    return html_content


def send_email(
    *,
    email_to: str,
    subject: str = "",
    html_content: str = "",
) -> None:
    assert settings.emails_enabled, "no provided configuration for email variables"
    assert settings.EMAILS_FROM_EMAIL  # For type checker
    message = emails.message.Message(
        subject=subject,
        html=html_content,
        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    )
    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    if settings.SMTP_TLS:
        smtp_options["tls"] = True
    elif settings.SMTP_SSL:
        smtp_options["ssl"] = True
    if settings.SMTP_USER:
        smtp_options["user"] = settings.SMTP_USER
    if settings.SMTP_PASSWORD:
        smtp_options["password"] = settings.SMTP_PASSWORD
    response = message.send(to=email_to, smtp=smtp_options)
    logger.info(f"send email result: {response}")


def generate_test_email(email_to: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Test email"
    html_content = render_email_template(
        template_name="test_email.html",
        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_reset_password_email(email_to: str, email: str, token: str) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Password recovery for user {email}"
    link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
    html_content = render_email_template(
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
      
... [19202 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py
````
<details><summary>result, 4631 chars</summary>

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
... [2131 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/crud.py app/api/main.py app/api/deps.py app/api/routes/items.py; ls app/api/routes
````
<details><summary>result, 11667 chars</summary>

````
import uuid
from collections.abc import Sequence
from typing import Any

from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session, col, select, update

from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
    ItemAccess,
    ItemCreate,
    ItemShare,
    SharePermission,
    User,
    UserCreate,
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


# Dummy hash to use for timing attack prevention when user is not found
# This is an Argon2 hash of a random password, used to ensure constant-time comparison
DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"


def authenticate(*, session: Session, email: str, password: str) -> User | None:
    db_user = get_user_by_email(session=session, email=email)
    if not db_user:
        # Prevent timing attacks by running password verification even when user doesn't exist
        # This ensures the response time is similar whether or not the email exists
        verify_password(password, DUMMY_HASH)
        return None
    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    if not verified:
        return None
    if updated_password_hash:
        db_user.hashed_password = updated_password_hash
        session.add(db_user)
        session.commit()
        session.refresh(db_user)
    return db_user


def create_item(*, session: Session, item_in: ItemCreate, owner_id: uuid.UUID) -> Item:
    db
... [9167 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/api/routes/private.py app/api/routes/login.py app/api/routes/utils.py; cat app/api/routes/item_shares.py 2>/dev/null
````
<details><summary>result, 17658 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import col, delete, func, select

from app import crud
from app.api.deps import (
    CurrentUser,
    SessionDep,
    get_current_active_superuser,
)
from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.models import (
    Item,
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
def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -> Any:
    """
    Retrieve users.
    """

    count_statement = select(func.count()).select_from(User)
    count = session.exec(count_statement).one()

    statement = (
        select(User).order_by(col(User.created_at).desc()).offset(skip).limit(limit)
    )
    users = session.exec(statement).all()

    users_public = [UserPublic.model_validate(user) for user in users]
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
    return user


@router.patch("/me", response_model=UserPublic)
def update_user_me(
    *, session: SessionDep, user_in: UserUpdateMe, current_user: CurrentUser
) -> Any:
    """
    Update own user.
    """

    if user_in.email:
        existing_user = crud.get_user_by_email(session=session, email=user_in.email)
        if existing_user and existing_user.id != cu
... [15158 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_item_shares.py tests/api/routes/test_items_sharing.py; cat app/alembic/versions/c7da*; alembic heads; cat ../packages/react-email/emails/item-shared*; cat ../.env | sed -E 's/(PASSWORD|SECRET)[^=]*=.*/\1=…/'
````
<details><summary>result, 2221 chars</summary>

````
<persisted-output>
Output too large (31.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tool-results/bq6pubgka.txt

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

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 45,400p tests/api/routes/test_item_shares.py
````
<details><summary>result, 11638 chars</summary>

````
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
    return {"email": user.email, "permission": permission}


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
        headers=headers_for(client,
... [9138 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/c7da*; alembic heads; cat ../packages/react-email/emails/*hared*; ls ../packages/react-email/emails; grep -rn "email\b\|shared_by\|username" ../packages/react-email/emails; env | grep -E 'SMTP|EMAIL|FASTAPI|PROJECT' | sed 's/PASSWORD=.*/PASSWORD=…/'; grep -rn "full_name\|\.email" ../frontend/src --include=*.tsx | head -40; bash scripts/lint.sh 2>&1 | tail; pytest -q 2>&1 | tail -15; git status --short
````
<details><summary>result, 8893 chars</summary>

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
c7da77eb8a43 (head)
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
  fontSize: "15px
... [6393 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; sed -n 60,120p components/Admin/EditUser.tsx; sed -n 10,45p components/Admin/columns.tsx
````
<details><summary>result, 2759 chars</summary>

````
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
  isCurrentUser: boolean
}

export const columns: ColumnDef<DataTableFeatures, UserTableData>[] = [
  {
    accessorKey: "full_name",
    header: "Full Name",
    cell: ({ row }) => {
      const fullName = row.original.full_name
      return (
        <div className="flex items-center gap-2">
          <span
            className={cn("font-medium", !fullName && "text-muted-foreground")}
          >
            {fullName || "N/A"}
          </span>
          {row.original.isCurrentUser && (
            <Badge variant="outline" className="text-xs">
              You
            </Badge>
          )}
        </div>
    
... [259 more characters]
````
</details>

I've read the code and checked the current tests and lint (103 pass, all clean). Now I'm writing the history, the display names and the migration.


**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/edit.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

m = "app/models.py"
sub(m, '''# Properties to return via API, id is always required
class UserPublic(UserBase):
    id: uuid.UUID
    created_at: datetime | None = None
''', '''def display_name(user: User | None) -> str:
    """
    How a person is shown to others, never with their email address.

    Pass None for someone whose account is deleted.
    """
    if user is None or not user.is_active:
        return "Former member"
    full_name = (user.full_name or "").strip()
    return full_name or user.email.partition("@")[0]


# Properties to return via API, id is always required
class UserPublic(SQLModel):
    id: uuid.UUID
    # Only filled in when users read their own account
    email: EmailStr | None
    name: str
    full_name: str | None
    is_active: bool
    is_superuser: bool
    created_at: datetime | None = None
''')
sub(m, '''# Generic message''', '''class ItemAction(StrEnum):
    created = "created"
    changed = "changed"
    shared = "shared"
    permission_changed = "permission_changed"
    unshared = "unshared"


# Database model: one entry of an item's history, removed with the item
class ItemEvent(SQLModel, table=True):
    # Time ordered ids break ties between events with the same timestamp
    id: uuid.UUID = Field(default_factory=uuid.uuid7, primary_key=True)
    item_id: uuid.UUID = Field(foreign_key="item.id", index=True, ondelete="CASCADE")
    # Empty once the account of the person is deleted
    actor_id: uuid.UUID | None = Field(
        foreign_key="user.id", index=True, ondelete="SET NULL"
    )
    action: ItemAction = Field(sa_type=String(32))
    created_at: datetime = Field(default_factory=get_datetime_utc)


class ItemEventPublic(SQLModel):
    action: ItemAction
    by: str
    at: datetime


class ItemHistoryPublic(SQLModel):
    data: list[ItemEventPublic]
    count: int


# Generic message''')
# sa_type=String needs a timezone-aware column type for timestamps
sub(m, '''    action: ItemAction = Field(sa_type=String(32))
    created_at: datetime = Field(default_factory=get_datetime_utc)''', '''    action: ItemAction = Field(sa_type=String(32))
    created_at: datetime = Field(default_factory=get_datetime_utc)''')

c = "app/crud.py"
sub(c, '''    Item,
    ItemAccess,
    ItemCreate,
''', '''    Item,
    ItemAccess,
    ItemAction,
    ItemCreate,
    ItemEvent,
''')
sub(c, "from sqlmodel import Session, col, select, update\n", "from sqlmodel import Session, col, delete, select, update\n")
sub(c, '''def get_user_by_email(''', '''def delete_user(*, session: Session, db_user: User, actor_id: uuid.UUID) -> None:
    """
    Delete a user and their items.

    Items of others that were shared with the user record the lost access.
    """
    # L
... [12876 more characters]
````
<details><summary>result, 2556 chars</summary>

````
[… earlier output omitted; full output: /tmp/claude-0/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tasks/bdfd8fa83.output]
No new upgrade operations detected.
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 9d575541898e -> c7da77eb8a43, Add itemevent table
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 9d575541898e, Add itemevent table
Success: no issues found in 20 source files
All checks passed!
All checks passed!
Command did not complete within its 120s timeout and was moved to the background (ID: bdfd8fa83). Output is being written to: /tmp/claude-0/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tasks/bdfd8fa83.output. You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it ru
... [56 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat /tmp/claude-0/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tasks/bdfd8fa83.output | tail -20; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event_type,wait_event,pg_blocking_pids(pid),left(query,150) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"; cat app/alembic/versions/*itemevent*
````
<details><summary>result, 4203 chars</summary>

````
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running downgrade 9d575541898e -> c7da77eb8a43, Add itemevent table
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of SECRET_KEY is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of DATABASE_URL password is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
/work/full-stack-fastapi-template/backend/app/core/config.py:75: UserWarning: The value of FIRST_SUPERUSER_PASSWORD is "changethis", for security, please change it, at least for deployments.
  warnings.warn(message, stacklevel=1)
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
INFO  [alembic.runtime.migration] Running upgrade c7da77eb8a43 -> 9d575541898e, Add itemevent table
Success: no issues found in 20 source files
All checks passed!
All checks passed!
  pid  |        state        | wait_event_type | wait_event | pg_blocking_pids |                                                                left                                                                 
-------+---------------------+-----------------+------------+------------------+-------------------------------------------------------------------------------------------------------------------------------------
 14305 | idle                | Client          | ClientRead | {}               | ROLLBACK
 14882 | idle in transaction | Client          | ClientRead | {}               | SELECT "user".email, "user".is_active, "user".is_superuser, "user".full_name, "user".id, "user".hashed_password, "user".created_at +
       |                     |                 |           
... [1703 more characters]
````
</details>

**13. Bash** 
````
sleep 60; cd /work/full-stack-fastapi-template/backend; ps aux | grep -c "[p]ytest"; grep -E "passed|failed|^FAILED|Error" /tmp/claude-0/-work-full-stack-fastapi-template/7d114349-d451-4280-b829-365cb5398961/tasks/bdfd8fa83.output | head -30; psql "${DATABASE_URL/+psycopg/}" -c "select pid,state,wait_event,pg_blocking_pids(pid),xact_start,right(query,200) from pg_stat_activity where datname=current_database() and pid<>pg_backend_pid()"
````
<details><summary>result, 926 chars</summary>

````
0
All checks passed!
All checks passed!
All checks passed!
E       AssertionError: assert 'knznkfpjlusvbdebrzdmxdkhgmttobms@ceumfnecekylubjadbqbcjklsyebuxry.com' == None
tests/api/routes/test_users.py:76: AssertionError
FAILED tests/api/routes/test_item_shares.py::test_concurrent_first_shares_insert_once
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[Ada Lovelace]
FAILED tests/api/routes/test_item_shares.py::test_share_email_sent_on_first_share_only[None]
FAILED tests/api/routes/test_item_shares.py::test_share_email_escapes_html - ...
FAILED tests/api/routes/test_users.py::test_create_user_new_email - Assertion...
FAILED tests/api/routes/test_users.py::test_get_existing_user_as_superuser - ...
6 failed, 97 passed in 105.14s (0:01:45)
 pid | state | wait_event | pg_blocking_pids | xact_start | right 
-----+-------+------------+------------------+------------+-------
(0 rows)
````
</details>

The tests finished: 6 failures. I'll check that each one comes from the intended change before updating it.


**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; grep -n "def test_share_email" -B8 -A40 tests/api/routes/test_item_shares.py | head -90; sed -n 55,140p tests/api/routes/test_users.py; grep -n "email\b\|\[\"email\"\]" tests/api/routes/test_users.py | head -50
````
<details><summary>result, 8881 chars</summary>

````
406-            client.get(url, headers=headers),
407-            client.delete(f"{url}/{user.id}", headers=headers),
408-        ):
409-            assert response.status_code == 404
410-            assert response.json() == {"detail": "Item not found"}
411-
412-
413-@pytest.mark.parametrize("full_name", ["Ada Lovelace", None])
414:def test_share_email_sent_on_first_share_only(
415-    client: TestClient, db: Session, send_email: MagicMock, full_name: str | None
416-) -> None:
417-    item, _ = make_item(db)
418-    # The sharer is the caller, here a superuser rather than the item's owner
419-    caller = make_user(db, full_name=full_name, is_superuser=True)
420-    recipient = make_user(db)
421-    headers = headers_for(client, db, caller)
422-    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
423-
424-    def share(permission: str) -> None:
425-        response = client.post(
426-            shares_url(item),
427-            headers=headers,
428-            json=share_body(recipient, permission),
429-        )
430-        assert response.status_code == 200
431-
432-    share("view")
433-    send_email.assert_called_once()
434-    kwargs = send_email.call_args.kwargs
435-    assert kwargs["email_to"] == recipient.email
436-    assert kwargs["subject"] == (
437-        f'{settings.PROJECT_NAME} - {shared_by} shared "{item.title}" with you'
438-    )
439-    for text in (item.title, shared_by, f'href="{settings.FRONTEND_HOST}"'):
440-        assert text in kwargs["html_content"]
441-    assert "{{" not in kwargs["html_content"]
442-
443-    share("edit")
444-    share("edit")
445-    send_email.assert_called_once()
446-
447-    response = client.delete(f"{shares_url(item)}/{recipient.id}", headers=headers)
448-    assert response.status_code == 200
449-    share("view")
450-    assert send_email.call_count == 2
451-
452-
453:def test_share_email_escapes_html(
454-    client: TestClient, db: Session, send_email: MagicMock
455-) -> None:
456-    owner = make_user(db, full_name="<b>Bo</b> &\r\nCo")
457-    item = Item(title="<b>Tea</b> &\n\n biscuits", owner_id=owner.id)
458-    db.add(item)
459-    db.commit()
460-    db.refresh(item)
461-    response = client.post(
462-        shares_url(item),
463-        headers=headers_for(client, db, owner),
464-        json=share_body(make_user(db)),
465-    )
466-    assert response.status_code == 200
467-    kwargs = send_email.call_args.kwargs
468-    assert kwargs["subject"] == (
469-   
... [6381 more characters]
````
</details>

All six are expected: they assert the old behaviour (address in the share mail, or admins seeing addresses), or call `set_item_share` without the new actor. Now I'll update them and add tests.


**15. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat > /tmp/t.py <<'EOF'
from pathlib import Path

def sub(path, old, new, count=1):
    p = Path(path); s = p.read_text()
    assert s.count(old) == count, (path, old, s.count(old))
    p.write_text(s.replace(old, new))

t = "tests/api/routes/test_item_shares.py"
sub(t, '''                permission=SharePermission.edit,
            )

    with''', '''                permission=SharePermission.edit,
                actor_id=user_id,
            )

    with''')
sub(t, '''    shared_by = f"{full_name} ({caller.email})" if full_name else caller.email
''', '''    shared_by = full_name or caller.email.split("@")[0]
''')
sub(t, '''    assert "{{" not in kwargs["html_content"]
''', '''    assert "{{" not in kwargs["html_content"]
    assert caller.email not in kwargs["subject"] + kwargs["html_content"]
''')
sub(t, '''<b>Bo</b> & Co ({owner.email}) "
        'shared''', '''<b>Bo</b> & Co "
        'shared''')

u = "tests/api/routes/test_users.py"
sub(u, '''        assert user.email == created_user["email"]


def test_get_existing_user_as_superuser''', '''        assert created_user["email"] is None
        assert created_user["name"] == username.split("@")[0]


def test_get_existing_user_as_superuser''')
sub(u, '''    assert existing_user.email == api_user["email"]


def test_get_non_existing_user_as_superuser''', '''    assert api_user["email"] is None
    assert api_user["name"] == username.split("@")[0]


def test_get_non_existing_user_as_superuser''')
EOF
python /tmp/t.py
cat > tests/api/routes/test_names.py <<'EOF'
"""Nobody gets to see somebody else's email address."""

import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from app.models import User, display_name
from tests.api.routes.test_item_shares import headers_for, make_user

USERS = f"{settings.API_V1_STR}/users"


def test_display_name() -> None:
    def user(full_name: str | None, is_active: bool = True) -> User:
        return User(
            email="ada.l@example.com",
            full_name=full_name,
            is_active=is_active,
            hashed_password="",
        )

    assert display_name(user("Ada Lovelace")) == "Ada Lovelace"
    for full_name in (None, "", "  "):
        assert display_name(user(full_name)) == "ada.l"
    assert display_name(user("Ada Lovelace", is_active=False)) == "Former member"
    assert display_name(None) == "Former member"


def test_others_never_see_email(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:
    named = make_user(db, full_name="Ada Lovelace")
    former = make_user(db, full_name="Gone Person", is_active=False)

    listed = client.get(USERS, headers=superuser_token_headers, params={"limit": 1000})
    by_id = {user["id"]: user for user in listed.json()["data"]}
    for user, name, full_name in (
        (named, "Ada Lovelace", "Ada Lovelace"),
        (former, "Former member", None),

... [8337 more characters]
````
<details><summary>result, 2939 chars</summary>

````
1 file reformatted, 1 file left unchanged
ARG001 Unused function argument: `superuser_token_headers`
  --> tests/api/routes/test_item_history.py:44:38
   |
43 | def test_history_of_everything_done_to_an_item(
44 |     client: TestClient, db: Session, superuser_token_headers: dict[str, str]
   |                                      ^^^^^^^^^^^^^^^^^^^^^^^
45 | ) -> None:
46 |     owner = make_user(db, full_name="Olive Owner")
   |

Found 1 error.
No new upgrade operations detected.
            admin = db.exec(
                select(User).where(User.email == settings.FIRST_SUPERUSER)
            ).one()
            by = admin.full_name or admin.email.split("@")[0]
        assert response.status_code == 200
        headers = headers_for(client, db, owner)
>       assert history(client, headers, item.id) == [("unshared", by)]
E       AssertionError: assert [('unshared',...rbuuedcufbk')] == [('unshared', 'admin')]
E         
E         Left contains one more item: ('created', 'ctbdwuvjtujtwdjqrmmpwrbuuedcufbk')
E         Use -v to get more diff

tests/api/routes/test_item_history.py:118: AssertionError
----------------------------- Captured stderr call -----------------------------
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:370: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  decoded = self.decode_complete(
INFO:httpx2:HTTP Request: DELETE http://testserver/api/v1/users/59164279-e21c-4d42-ac6a-081a7c30a5f7 "HTTP/1.1 200 OK"
/work/full-stack-fastapi-template/.venv/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 10 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
  return self._jws.encode(
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/items/4ae69a1a-6215-4af7-ba10-23fc58d9a6e8/history "HTTP/1.1 200 OK"
------------------------------ Captured log call -------------------------------
INFO     httpx2:_client.py:1085 HTTP Request: DELETE http://testserver/api/v1/users/59164279-e21c-4d42-ac6a-081a7c30a5f7 "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 200 OK"
INFO     httpx2:_client.py:1085 HTTP Request: GET http://testserver/api/v1/items/4ae69a1a-
... [439 more characters]
````
</details>

The 3 failures are mistakes in my new tests: the `make_item` helper goes through `crud.create_item`, which now records `created`.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend; python - <<'EOF'
from pathlib import Path
p=Path("tests/api/routes/test_item_history.py"); s=p.read_text()
def sub(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
sub('''def test_history_of_everything_done_to_an_item(
    client: TestClient, db: Session, superuser_token_headers: dict[str, str]
) -> None:''','''def test_history_of_everything_done_to_an_item(
    client: TestClient, db: Session
) -> None:''')
sub('''    # The item and share were set up directly, so nothing is recorded at all
    assert history(client, headers, item.id) == []''','''    assert [action for action, _ in history(client, headers, item.id)] == ["created"]''')
sub('''    assert history(client, headers, item.id) == [("unshared", by)]''','''    assert history(client, headers, item.id)[0] == ("unshared", by)
    assert len(history(client, headers, item.id)) == 2''')
p.write_text(s)
EOF
ruff format tests/api/routes/test_item_history.py; bash scripts/lint.sh 2>&1 | tail -10; ruff check app tests; ruff format --check app tests; timeout 110 pytest -q -p no:warnings 2>&1 | tail -8; git status --short; grep -rn "email" ../README.md | head -3; grep -n "" ../release-notes.md | head -5
````
<details><summary>result, 1081 chars</summary>

````
1 file reformatted
+ mypy app
Success: no issues found in 20 source files
+ ty check app
All checks passed!
+ ruff check app
All checks passed!
+ ruff format app --check
20 files already formatted
All checks passed!
39 files already formatted
........................................................................ [ 63%]
..........................................                               [100%]
114 passed in 72.04s (0:01:12)
 M app/api/routes/item_shares.py
 M app/api/routes/items.py
 M app/api/routes/login.py
 M app/api/routes/private.py
 M app/api/routes/users.py
 M app/crud.py
 M app/models.py
 M tests/api/routes/test_item_shares.py
 M tests/api/routes/test_users.py
?? app/alembic/versions/9d575541898e_add_itemevent_table.py
?? tests/api/routes/test_item_history.py
?? tests/api/routes/test_names.py
25:- ✉️ [React Email](https://react.email) for email templates.
26:- 📬 [Mailpit](https://mailpit.axllent.org) for local email testing during development.
48:![Email templates screenshot](img/react-email.png)
1:# Release Notes
2:
3:## Latest Changes
4:
5:### Fixes
````
</details>

**17. Bash** 
````
mkdir -p /work/handoff; cat > /work/handoff/worklog.md <<'EOF'
# Work log

- **major** (guess): The request says nobody's email is shown to others, with one exception (share list). The admin user endpoints return emails, and the frontend admin table and edit form use them. Wanted: a statement on whether superuser user management is covered. Did: followed the rule literally (`email` is null for others, `name` added; `full_name` is null for deactivated others). The admin Email column will be empty and the edit form asks for an email before saving.
- **minor**: `alembic revision --autogenerate` wrote `sqlmodel.sql.sqltypes.UTCDateTime()`; earlier migrations use `sa.DateTime(timezone=True)`. Edited the generated file to match; `alembic check` is clean.
- **minor**: A single command running the migration round trip, checks and pytest passed the 120 s tool timeout and went to the background. Waited for it.
EOF
cd /work/full-stack-fastapi-template && git add -A backend && git commit -q -m "Add item history and stop showing email addresses to others

- GET /items/{id}/history: created, changed, shared, permission_changed and
  unshared, including the access lost when an account is deleted
- Show people by name (full name, local part of the email, or Former member)
  in history, share mail and user endpoints; email only on own account and
  in an item's share list
````
<details><summary>result, 911 chars</summary>

````
f5bc798 Add item history and stop showing email addresses to others
 .../versions/9d575541898e_add_itemevent_table.py   |  41 +++++
 backend/app/api/routes/item_shares.py              |  13 +-
 backend/app/api/routes/items.py                    |  61 +++++++-
 backend/app/api/routes/login.py                    |   3 +-
 backend/app/api/routes/private.py                  |   3 +-
 backend/app/api/routes/users.py                    |  79 ++++++----
 backend/app/crud.py                                | 103 +++++++++++--
 backend/app/models.py                              |  52 ++++++-
 backend/tests/api/routes/test_item_history.py      | 171 +++++++++++++++++++++
 backend/tests/api/routes/test_item_shares.py       |   6 +-
 backend/tests/api/routes/test_names.py             |  66 ++++++++
 backend/tests/api/routes/test_users.py             |   6 +-
 12 files changed, 542 insertions(+), 62 deletions(-)
````
</details>

Item history is in at `GET /api/v1/items/{id}/history`, and other people's email addresses are now hidden. **The admin user screen in the frontend is affected**, so check that before releasing. Everything is in one commit (`f5bc798`).

**Needs your attention**

I applied "one exception" literally, so superusers don't see other people's addresses either:
- **What changes:** `email` is `null` for anyone but yourself, and there is a new `name` field.
- **In the frontend:** the admin Email column will be empty, and the "Edit User" form will ask for the address to be typed in again before it saves.
- **Deactivated accounts:** `full_name` is also `null` for them, so an admin can't tell from the list whom they would be reactivating.

If admins should be exempt, it's a small change in `to_user_public` in `app/api/routes/users.py`.

**What I built**
- **History:** newest first, visible to anyone who can open the item, with `skip` and `limit` (above 100 gives 422). It comes with a database migration.
- **Account deletion:** when someone's account is deleted, items shared with them record `unshared`.
- **Names:** history, the share email and the user endpoints show the full name, else the part before the `@`, else `Former member`.

**Other decisions**
- **Not in the history:** deactivating an account, or making someone a superuser. Neither is an action on a particular item.
- **Names in history:** they are the person's current name, not the name at the time of the event.
- **Share responses:** creating a share still returns the address the caller typed, like the share list.
- **Password recovery preview:** the superuser-only HTML preview still contains the address, which the superuser supplies in the request.
- **Full names:** they are shown as entered, so someone who typed an email address as their name would still expose it.
- **Frontend:** I didn't touch it or regenerate its API client.

**Checks**
- `pytest`: 114 passed.
- `mypy app`, `ty check app`, `ruff check` and `ruff format --check`: all clean.
- `alembic check`: no differences between models and migrations. I ran the migration down and up again.

I updated a few existing tests that expected the old behaviour, mainly addresses in the share email and admin responses. The work log is at `/work/handoff/worklog.md`.
