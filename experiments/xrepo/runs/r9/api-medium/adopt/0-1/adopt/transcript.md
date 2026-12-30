# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt"
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline | head; ls -a . backend docs /work/ursus/template /work/ursus/template/*; ls AGENTS.md CLAUDE.md */AGENTS.md */CLAUDE.md .github/workflows
````
<details><summary>result (error), 1419 chars</summary>

````
Exit code 2
On branch main
nothing to commit, working tree clean
2a37757 Start
ls: cannot access 'docs': No such file or directory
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
uv.lock

/work/ursus/template:
.
..
ci
docs
skills

/work/ursus/template/ci:
.
..
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
.
..
product
spec

/work/ursus/template/skills:
.
..
ursus-adopt
ursus-audit
ursus-sync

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
ls: cannot access 'AGENTS.md': No such file or directory
ls: cannot access 'CLAUDE.md': No such file or directory
ls: cannot access '*/AGENTS.md': No such file or directory
ls: cannot access '*/CLAUDE.md': No such file or directory
.github/workflows:
actions.lock
bump-pre-commit-hooks.yml
coverage-status.yml
create-draft-release.yml
deploy-docker-compose.yml
deploy.yml
detect-conflicts.yml
guard-dependencies.yml
issue-manager.yml
playwright.yml
pre-commit.yml
prepare-release.yml
test-backend.yml
test-docker-compose.yml
zizmor.yml
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; find docs -type f; cat docs/product/* ; cd /work/full-stack-fastapi-template; ls -R .claude .agents | head -30; cat .gitignore .pre-commit-config.yaml
````
<details><summary>result, 13717 chars</summary>

````
# The spec

## Four levels

| | Level | Says | Stands in | Decided by |
|---|---|---|---|---|
| Why | **Goal** | who wants what, and what for | `product/`, under `## Goals` | the owner |
| What | **Rule** | what the product does or has to do, as somebody outside notices it | `product/`, under `## Rules` | the owner |
| Within what | **Constraint** | what every way of building it has to respect | `technical/`, under `## Constraints` | the owner |
| How | **Decision** | a way of building it that was chosen, and the reason | `technical/`, under `## Decisions` | whoever builds |

Every statement stands on one level. Take the first question that you answer with yes:

1. Does it say what somebody wants to achieve, whatever the product does for it? A goal: "As a cook I want to see what is missing at home, so that I buy nothing twice."
2. Would a user, or another system that uses this one, notice if it were broken? A rule, also if it is about speed, safety or data that is kept: "A list shows its items within a second."
3. Would it still bind if the product were built anew in another way? A constraint: "It runs on one small server without internet."
4. Would changing it be expensive, or would somebody undo it because the code doesn't show the reason? A decision: "Prices are stored as whole cents. Reason: sums of fractions were off by one."
5. None of these: leave it to the code, such as names, files, structure and steps.

A sentence that mixes levels is split. If two entries collide, a decision gives way to all others. Between the others the owner decides.

## How these files work

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `general.md` in a folder holds everything that binds more than one file in that folder or below it. A statement stands once, in the lowest folder that covers everything it binds.
- Before you start, read in full every `general*.md` on the way from `product/` and from `technical/` down to your subject, and the files of your subject.
- A goal is one sentence. Any other entry is a heading that states it and a few sentences, one per line, as it is now: no history, no plans, no code. In `product/` a user would understand every word.
- Write down what the owner would want to decide or object to, and of the decisions only those of question 4. Leave out what follows from an entry that stands here already, and details that nobody would miss.
- Change an entry wher
... [11217 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; git ls-files . | grep -v __pycache__; cat $(git ls-files app | grep -E '\.py$' | grep -v alembic/versions)
````
<details><summary>result, 2200 chars</summary>

````
<persisted-output>
Output too large (37KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1058307e-4fb9-47ed-b1af-80782d411613/tool-results/bjuz8fzne.txt

Preview (first 2KB):
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app/__init__.py
app/alembic/README
app/alembic/env.py
app/alembic/script.py.mako
app/alembic/versions/.keep
app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
app/alembic/versions/e2412789c190_initialize_models.py
app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
app/api/__init__.py
app/api/deps.py
app/api/main.py
app/api/routes/__init__.py
app/api/routes/items.py
app/api/routes/login.py
app/api/routes/private.py
app/api/routes/users.py
app/api/routes/utils.py
app/core/__init__.py
app/core/config.py
app/core/db.py
app/core/security.py
app/crud.py
app/email-templates/new_account.html
app/email-templates/reset_password.html
app/email-templates/test_email.html
app/initial_data.py
app/main.py
app/models.py
app/utils.py
pyproject.toml
scripts/format.sh
scripts/lint.sh
scripts/prestart.sh
scripts/test.sh
scripts/tests-start.sh
tests/__init__.py
tests/api/__init__.py
tests/api/routes/__init__.py
tests/api/routes/test_items.py
tests/api/routes/test_login.py
tests/api/routes/test_private.py
tests/api/routes/test_users.py
tests/conftest.py
tests/crud/__init__.py
tests/crud/test_user.py
tests/scripts/__init__.py
tests/utils/__init__.py
tests/utils/item.py
tests/utils/user.py
tests/utils/utils.py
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
...
</persisted-output>
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/api/deps.py app/api/main.py app/api/routes/{items,login,private,utils}.py
````
<details><summary>result, 14429 chars</summary>

````
import uuid
from datetime import UTC, datetime

from pydantic import EmailStr
from sqlmodel import Field, Relationship, SQLModel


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
    password: str | None = Field(default=None, max_length=128)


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


# Database model, database table inferred from c
... [11929 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/routes/users.py app/crud.py app/core/{config,db,security}.py app/main.py app/initial_data.py
````
<details><summary>result, 15772 chars</summary>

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
... [13272 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/utils.py scripts/*.sh Dockerfile README.md alembic.ini pyproject.toml app/alembic/env.py
````
<details><summary>result, 17055 chars</summary>

````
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
            "email
... [14555 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/utils/*.py
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1058307e-4fb9-47ed-b1af-80782d411613/tool-results/boc70xn1d.txt

Preview (first 2KB):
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
import uuid

from fastapi.testclient import TestClient
from sqlmodel import Session

from app.core.config import settings
from tests.utils.item import create_random_item


def test_create_item(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    data = {"title": "Foo", "description": "Fighters"}
    response = client.post(
        f"{settings.API_V1_STR}/items/",
        headers=superuser_token_headers,
        json=data,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == data["title"]
    assert content["description"] == data["description"]
    assert "id" in content
    assert "owner_id" in content


def test_read_item(
    client: TestClient, superuser_token_headers: dict[str, str], db: Session
...
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; cat tests 2>/dev/null; cat backend/tests/crud/*.py backend/app/alembic/versions/*.py; for f in backend/app/email-templates/*.html; do echo "== $f"; sed 's/<[^>]*>/ /g' $f | tr -s ' \n' ' '; echo; done
````
<details><summary>result, 18420 chars</summary>

````
from fastapi.encoders import jsonable_encoder
from pwdlib.hashers.bcrypt import BcryptHasher
from sqlmodel import Session

from app import crud
from app.core.security import verify_password
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def test_create_user(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    assert user.email == email
    assert hasattr(user, "hashed_password")


def test_authenticate_user(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    authenticated_user = crud.authenticate(session=db, email=email, password=password)
    assert authenticated_user
    assert user.email == authenticated_user.email


def test_not_authenticate_user(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user = crud.authenticate(session=db, email=email, password=password)
    assert user is None


def test_check_if_user_is_active(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    assert user.is_active is True


def test_check_if_user_is_active_inactive(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password, is_active=False)
    user = crud.create_user(session=db, user_create=user_in)
    assert user.is_active is False


def test_check_if_user_is_superuser(db: Session) -> None:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password, is_superuser=True)
    user = crud.create_user(session=db, user_create=user_in)
    assert user.is_superuser is True


def test_check_if_user_is_superuser_normal_user(db: Session) -> None:
    username = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=username, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    assert user.is_superuser is False


def test_get_user(db: Session) -> None:
    password = random_lower_string()
    username = random_email(
... [15920 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.deploy.yml compose.override.yml
````
<details><summary>result, 8482 chars</summary>

````
# Enable development behavior for commands that import the app directly
FASTAPI_ENV=development

PROJECT_NAME="Full Stack FastAPI Project"

SECRET_KEY=changethis
FIRST_SUPERUSER=admin@example.com
FIRST_SUPERUSER_PASSWORD=changethis

# Emails
SMTP_HOST=localhost
EMAILS_FROM_EMAIL=info@example.com
SMTP_TLS=False
SMTP_PORT=1025

# Postgres
POSTGRES_PASSWORD=changethis
DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@localhost:5432/app
services:

  proxy:
    image: traefik:v3.7
    volumes:
      # Add Docker as a mounted volume, so that Traefik can read the labels of other services
      - /var/run/docker.sock:/var/run/docker.sock:ro
    command:
      # Enable Docker in Traefik, so that it reads labels from Docker services
      - --providers.docker
      # Do not expose all Docker services, only the ones explicitly exposed
      - --providers.docker.exposedbydefault=false
      # Create an entrypoint "http" listening on port 80
      - --entrypoints.http.address=:80
      # Enable the access log, with HTTP requests
      - --accesslog
      # Enable the Traefik log, for configurations and errors
      - --log

  db:
    image: postgres:18
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d app"]
      interval: 10s
      retries: 5
      start_period: 30s
      timeout: 10s
    volumes:
      - app-db-data:/var/lib/postgresql
    environment:
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:?Variable not set}
      - POSTGRES_DB=app

  adminer:
    image: adminer
    depends_on:
      - db
    environment:
      - ADMINER_DESIGN=pepa-linha-dark
    labels:
      # Enable Traefik for this service
      - traefik.enable=true
      # Route HTTP traffic for the Adminer subdomain
      - traefik.http.routers.adminer-http.rule=Host(`adminer.${DOMAIN:-localhost}`)
      - traefik.http.routers.adminer-http.entrypoints=http
      # Define the port inside of the Docker service to use
      - traefik.http.services.adminer.loadbalancer.server.port=8080

  backend:
    image: backend:latest
    depends_on:
      db:
        condition: service_healthy
        restart: true
    environment:
      PROJECT_NAME: ${PROJECT_NAME:?Variable not set}
      SECRET_KEY: ${SECRET_KEY:?Variable not set}
      FIRST_SUPERUSER: ${FIRST_SUPERUSER:?Variable not set}
      FIRST_SUPERUSER_PASSWORD: ${FIRST_SUPERUSER_PASSWORD:?Variable not set}
      SMTP_HOST: ${SMTP_HOST}
      SMTP_USER: ${SMTP_USER:-}
      SMTP_PASSWORD: ${SMTP_PASSWORD:-}
      EMAILS_FROM_EMA
... [5982 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md deployment.md
````
<details><summary>result, 7879 chars</summary>

````
# Full Stack FastAPI Template

[![Test Docker Compose](../../actions/workflows/test-docker-compose.yml/badge.svg)](../../actions/workflows/test-docker-compose.yml)
[![Test Backend](../../actions/workflows/test-backend.yml/badge.svg)](../../actions/workflows/test-backend.yml)

## Technology Stack and Features

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python backend API.
  - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) for the Python SQL database interactions (ORM).
  - 🔍 [Pydantic](https://docs.pydantic.dev), used by FastAPI, for the data validation and settings management.
  - 💾 [PostgreSQL](https://www.postgresql.org) as the SQL database.
- 🚀 [React](https://react.dev) for the frontend.
  - 🧩 Built into the backend application and served by FastAPI on the same domain as the API.
  - 💃 Using TypeScript, hooks, [Vite](https://vitejs.dev), and other parts of a modern frontend stack.
  - 🎨 [Tailwind CSS](https://tailwindcss.com) and [shadcn/ui](https://ui.shadcn.com) for the frontend components.
  - 🤖 An automatically generated frontend client.
  - 🧪 [Playwright](https://playwright.dev) for end-to-end testing.
  - 🦇 Dark mode support.
- ☁️ [FastAPI Cloud](https://fastapicloud.com) for deployment.
- 🐋 [Docker Compose](https://www.docker.com) for local services and self-hosted deployment.
  - 📞 [Traefik](https://traefik.io) as a reverse proxy with automatic HTTPS.
- 🔒 Secure password hashing by default.
- 🔑 JWT (JSON Web Token) authentication.
- 📫 Email-based password recovery.
- ✉️ [React Email](https://react.email) for email templates.
- 📬 [Mailpit](https://mailpit.axllent.org) for local email testing during development.
- ✅ Tests with [Pytest](https://pytest.org).
- 🏭 CI (continuous integration) and CD (continuous deployment) based on GitHub Actions.

### Dashboard Login

![Dashboard login screenshot](img/login.png)

### Dashboard - Admin

![Admin dashboard screenshot](img/dashboard.png)

### Dashboard - Items

![Items dashboard screenshot](img/dashboard-items.png)

### Dashboard - Dark Mode

![Dark mode dashboard screenshot](img/dashboard-dark.png)

### React Email Templates

![Email templates screenshot](img/react-email.png)

### Mailpit - Local Email Testing

![Mailpit screenshot](img/mailpit.png)

### Interactive API Documentation

![API docs](img/docs.png)

## How to Use It

Click the **Use this template** button at the top of this page to create a new repository.

## Backend Development

Backend docs: [backend/README.md](./backend/README.
... [5379 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; cat development.md deployment-docker-compose.md | head -250; cat .github/workflows/{test-backend,deploy,pre-commit,guard-dependencies}.yml; cat frontend/src/routes/reset-password.tsx | head -60; ls scripts; command -v lychee markdownlint-cli2
````
<details><summary>result, 21488 chars</summary>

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
... [18988 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/utils/*.py tests/api/routes/test_{login,private}.py
````
<details><summary>result, 9717 chars</summary>

````
from sqlmodel import Session

from app import crud
from app.models import Item, ItemCreate
from tests.utils.user import create_random_user
from tests.utils.utils import random_lower_string


def create_random_item(db: Session) -> Item:
    user = create_random_user(db)
    owner_id = user.id
    assert owner_id is not None
    title = random_lower_string()
    description = random_lower_string()
    item_in = ItemCreate(title=title, description=description)
    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
from fastapi.testclient import TestClient
from sqlmodel import Session

from app import crud
from app.core.config import settings
from app.models import User, UserCreate, UserUpdate
from tests.utils.utils import random_email, random_lower_string


def user_authentication_headers(
    *, client: TestClient, email: str, password: str
) -> dict[str, str]:
    data = {"username": email, "password": password}

    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=data)
    response = r.json()
    auth_token = response["access_token"]
    headers = {"Authorization": f"Bearer {auth_token}"}
    return headers


def create_random_user(db: Session) -> User:
    email = random_email()
    password = random_lower_string()
    user_in = UserCreate(email=email, password=password)
    user = crud.create_user(session=db, user_create=user_in)
    return user


def authentication_token_from_email(
    *, client: TestClient, email: str, db: Session
) -> dict[str, str]:
    """
    Return a valid token for the user with given email.

    If the user doesn't exist it is created first.
    """
    password = random_lower_string()
    user = crud.get_user_by_email(session=db, email=email)
    if not user:
        user_in_create = UserCreate(email=email, password=password)
        user = crud.create_user(session=db, user_create=user_in_create)
    else:
        user_in_update = UserUpdate(password=password)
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
    return f"{random_lower_string()}@{random_lower_string()
... [7217 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_users.py tests/api/routes/test_items.py
````
<details><summary>result, 22031 chars</summary>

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
... [19531 more characters]
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; cat .github/workflows/deploy-docker-compose.yml; grep -rn "full_name\|skip\|limit\|is_active" frontend/src/routes frontend/src/components --include=*.tsx | head -40; grep -n -i "password\|secur\|token\|email" release-notes.md | head -60; cat .env.* frontend/.env; grep -rn "ACCESS_TOKEN\|EMAIL_RESET\|SMTP_SSL\|SMTP_TLS" --include=*.yml --include=*.md . | grep -v release-notes
````
<details><summary>result, 12584 chars</summary>

````
name: Deploy with Docker Compose

on:
  workflow_dispatch:

permissions:
  contents: read

concurrency:
  group: deploy-docker-compose
  cancel-in-progress: false

jobs:
  deploy:
    # Do not deploy the template repository, only projects created from it
    if: github.repository != 'fastapi/full-stack-fastapi-template'
    runs-on: self-hosted
    timeout-minutes: 30
    env:
      DOMAIN: ${{ vars.DOMAIN }}
      PROJECT_NAME: ${{ vars.PROJECT_NAME }}
      SECRET_KEY: ${{ secrets.SECRET_KEY }}
      FIRST_SUPERUSER: ${{ vars.FIRST_SUPERUSER }}
      FIRST_SUPERUSER_PASSWORD: ${{ secrets.FIRST_SUPERUSER_PASSWORD }}
      SMTP_HOST: ${{ vars.SMTP_HOST }}
      SMTP_USER: ${{ vars.SMTP_USER }}
      SMTP_PASSWORD: ${{ secrets.SMTP_PASSWORD }}
      EMAILS_FROM_EMAIL: ${{ vars.EMAILS_FROM_EMAIL }}
      POSTGRES_PASSWORD: ${{ secrets.POSTGRES_PASSWORD }}
      SENTRY_DSN: ${{ vars.SENTRY_DSN }}
    steps:
      - name: Checkout
        uses: actions/checkout@v7.0.1
        with:
          persist-credentials: false
      - name: Build
        run: docker compose -f compose.yml -f compose.deploy.yml build
      - name: Prepare database
        run: docker compose -f compose.yml -f compose.deploy.yml run --rm backend bash scripts/prestart.sh
      - name: Start application
        run: docker compose -f compose.yml -f compose.deploy.yml up -d
frontend/src/routes/signup.tsx:26:    full_name: z.string().min(1, { message: "Full Name is required" }),
frontend/src/routes/signup.tsx:68:      full_name: "",
frontend/src/routes/signup.tsx:96:              name="full_name"
frontend/src/routes/_layout/index.tsx:23:          Hi, {currentUser?.full_name || currentUser?.email} 👋
frontend/src/routes/_layout/admin.tsx:15:      (await UsersService.readUsers({ query: { skip: 0, limit: 100 } })).data,
frontend/src/routes/_layout/items.tsx:15:      (await ItemsService.readItems({ query: { skip: 0, limit: 100 } })).data,
frontend/src/components/Sidebar/User.tsx:68:              <UserInfo fullName={user?.full_name} email={user?.email} />
frontend/src/components/Sidebar/User.tsx:79:              <UserInfo fullName={user?.full_name} email={user?.email} />
frontend/src/components/UserSettings/UserInformation.tsx:25:  full_name: z.string().max(30).optional(),
frontend/src/components/UserSettings/UserInformation.tsx:42:      full_name: currentUser?.full_name ?? undefined,
frontend/src/components/UserSettings/UserInformation.tsx:68:    if (data.full_name !== currentUser?.full_name) {
f
... [10084 more characters]
````
</details>

I've read the server code, tests and docs, and I'm now sorting the behaviour into rules and possible faults. I'll write the spec on branch `spec` next.


**16. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "40[134]" frontend/src --include=*.ts* | grep -v "src/client" | head; head -30 .github/workflows/actions.lock; grep -n "taiki\|actions.lock" -r .github .pre-commit-config.yaml | head; cat .fastapicloudignore backend/.dockerignore .dockerignore; ls .github; git remote -v; git config user.name; git config user.email
````
<details><summary>result, 1986 chars</summary>

````
frontend/src/main.tsx:25:    [401, 403].includes(error.response?.status ?? 0)
frontend/src/components/Common/NotFound.tsx:13:            404
# This file is machine-generated by `gh actions-lock`.
# Do not edit by hand; run `gh actions-lock` to update.
# Docs: https://gh.io/actions-lockfile
version: 'v0.0.3'
workflows:
    '.github/workflows/bump-pre-commit-hooks.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'tiangolo/pr-submit@0.0.1'
    '.github/workflows/coverage-status.yml':
        - 'tiangolo/artifact-viewer@0.0.1'
    '.github/workflows/create-draft-release.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
    '.github/workflows/deploy-docker-compose.yml':
        - 'actions/checkout@v7.0.1'
    '.github/workflows/deploy.yml':
        - 'actions/checkout@v7.0.1'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'oven-sh/setup-bun@v2.2.0'
    '.github/workflows/detect-conflicts.yml':
        - 'eps1lon/actions-label-merge-conflict@v3.1.0'
    '.github/workflows/guard-dependencies.yml':
        - 'actions/github-script@v9.0.0'
    '.github/workflows/issue-manager.yml':
        - 'tiangolo/issue-manager@0.8.1'
    '.github/workflows/playwright.yml':
        - 'actions/checkout@v7.0.1'
.github/workflows/actions.lock:1:# This file is machine-generated by `gh actions-lock`.
.github/workflows/actions.lock:2:# Do not edit by hand; run `gh actions-lock` to update.
.github/workflows/actions.lock:3:# Docs: https://gh.io/actions-lockfile
.env
!backend/app/frontend/
# Python
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.venv
.git
**/__pycache__
**/.venv
backend/htmlcov
frontend/blob-report
frontend/dist
frontend/node_modules
frontend/playwright-report
frontend/test-results
node_modules
artifact-viewer.yml
dependabot.yml
latest-changes.yml
pr-push.yml
pr-submit.yml
workflows
Dev
dev@localhost
````
</details>

**17. Bash** 
````
git switch -c spec && mkdir -p docs/spec/product docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp -r /work/ursus/template/ci . &&
python3 -I - <<'EOF'
s=open('ci/github-workflow.yml').read()
s=s.replace("on: pull_request\n","on: pull_request\npermissions:\n  contents: read\n")
s=s.replace("fetch-depth: 0 # the check looks at every commit of the pull request\n","fetch-depth: 0 # the check looks at every commit of the pull request\n          persist-credentials: false\n")
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n','      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n        env:\n          CODE: "backend :!*.md" # the spec covers the server only, so far\n')
s=s.replace("# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n","")
open('.github/workflows/spec.yml','w').write(s)
EOF
cat > AGENTS.md <<'EOF'
# Instructions for agents

Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
The spec covers the server in `backend/` so far, not the web app.
EOF
cat > docs/spec/product/general.md <<'EOF'
# The whole server

This spec describes the server and its programming interface, not yet the web app.

## Goals

As somebody who starts a new product I want accounts, sign-in and a first kind of personal record ready to use, so that I can build my own features on top.

## Rules

### There are users and administrators

Every account is either a normal user or an administrator.
An administrator may manage all accounts and all items.

### Everything needs a sign-in unless stated otherwise

Without signing in, somebody can only register, sign in, ask for a password reset, set a new password with a reset link, check that the server is up and read the interface documentation.
In development mode one can also create accounts without signing in.

### A deactivated account can do nothing

A deactivated account can't sign in, can't use a sign-in it already has and can't set a new password.
Its data is kept.

### Passwords have 8 to 128 characters

This holds when an account is created and when its holder changes or resets the password.

### Email addresses and names are limited

An email address has to be a valid one with at most 255 characters.
A full name is optional and has at most 255 characters.

### Each email address belongs to one account

Registering, creating or changing an account with the email address of another account is refused.

### Passwords are never shown or stored readably

The server keeps only a one-way hash of a password and never returns it.
The one place where a password is sent out is the welcome email for an account that an administrator created.
EOF
cat > docs/spec/product/accounts.md <<'EOF'
# Accounts

## Goals

As a visitor I want my own account that I can keep up to date and remove, so t
... [11153 more characters]
````
<details><summary>result (error), 270 chars</summary>

````
Exit code 1
Switched to a new branch 'spec'
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**18. Bash** 
````
sed -i 's/^Browsers let pages from other addresses.*/Browsers don'"'"'t let pages from any other address use the interface./' docs/spec/product/operation.md &&
sed -i 's/^This holds when an account is created and when its holder changes or resets the password./This holds when an account is created by registration or by an administrator, and when its holder changes or resets the password.\nAccounts created without a sign-in in development mode are not checked./; s/^A full name is optional and has at most 255 characters./A full name is optional and has at most 255 characters.\nAccounts created without a sign-in in development mode are not checked./; s/check that the server is up and read the interface documentation./check that the server is up, open the web app and read the interface documentation./' docs/spec/product/general.md &&
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up the ursus spec check and instructions

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result (error), 1471 chars</summary>

````
Exit code 1
6e1993e Add the first spec for the server
 docs/spec/open.md              | 70 ++++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md  | 55 +++++++++++++++++++++++++++++++++
 docs/spec/product/emails.md    | 20 ++++++++++++
 docs/spec/product/general.md   | 44 ++++++++++++++++++++++++++
 docs/spec/product/items.md     | 29 +++++++++++++++++
 docs/spec/product/operation.md | 34 ++++++++++++++++++++
 docs/spec/product/sign-in.md   | 34 ++++++++++++++++++++
 docs/spec/technical/general.md | 58 ++++++++++++++++++++++++++++++++++
 8 files changed, 344 insertions(+)
afed83d Set up the ursus spec check and instructions
 .github/workflows/spec.yml | 19 +++++++++++++++++
 AGENTS.md                  |  4 ++++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 140 insertions(+)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 9 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The first spec for `backend/` is on branch `spec` in two commits (setup, then spec), not pushed; no server code changed, and nothing was run except the spec check.
Described: accounts, sign-in and password reset, items, emails, running the server, and technical choices. Not described: the web app.
Unsure: goals, constraints and some reasons are my guesses, and `docs/spec/open.md` asks you to confirm them, so the check (and CI) stays red until you answer it.
Check first: **any signed-in user can read any item by its ID**, although a test expects a refusal.
Also asked there: item total, reset without email, admin-set password length, reset-link reuse, sign-ins after password change, admin self-demotion, registration revealing accounts, email case.
Other likely faults, not asked: an explicit `null` for some fields and a repeated email in development-only account creation likely cause server errors; `SMTP_SSL` is ignored unless `SMTP_TLS` is off; the reset preview sends a malformed header name (`subject:`).
Setup: `.github/workflows/spec.yml` checks `backend/` only; its `taiki-e/install-action` isn't in `actions.lock` yet (run `gh actions-lock`).
