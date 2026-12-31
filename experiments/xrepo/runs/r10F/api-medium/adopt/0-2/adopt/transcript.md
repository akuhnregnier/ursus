# 0-2 / adopt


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
cd /work/full-stack-fastapi-template; git status --short | head; git log --oneline | head -5; ls -a . backend .claude /work/ursus/template /work/ursus/template/*; ls docs; cat /work/ursus/template/docs/spec/README.md; cat /work/ursus/template/ci/*; ls AGENTS.md CLAUDE.md */AGENTS.md */CLAUDE.md 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
8994af8 Start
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

.claude:
.
..
skills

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
ls: cannot access 'docs': No such file or directory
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

- A folder in `product/` is a part of the product, a fi
... [7539 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; git ls-files backend .github scripts compose*.yml .env README.md development.md deployment.md | cat
````
<details><summary>result, 2802 chars</summary>

````
.env
.github/artifact-viewer.yml
.github/dependabot.yml
.github/latest-changes.yml
.github/pr-push.yml
.github/pr-submit.yml
.github/workflows/actions.lock
.github/workflows/bump-pre-commit-hooks.yml
.github/workflows/coverage-status.yml
.github/workflows/create-draft-release.yml
.github/workflows/deploy-docker-compose.yml
.github/workflows/deploy.yml
.github/workflows/detect-conflicts.yml
.github/workflows/guard-dependencies.yml
.github/workflows/issue-manager.yml
.github/workflows/playwright.yml
.github/workflows/pre-commit.yml
.github/workflows/prepare-release.yml
.github/workflows/test-backend.yml
.github/workflows/test-docker-compose.yml
.github/workflows/zizmor.yml
README.md
backend/.dockerignore
backend/.gitignore
backend/Dockerfile
backend/README.md
backend/alembic.ini
backend/app/__init__.py
backend/app/alembic/README
backend/app/alembic/env.py
backend/app/alembic/script.py.mako
backend/app/alembic/versions/.keep
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
backend/app/alembic/versions/e2412789c190_initialize_models.py
backend/app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
backend/app/api/__init__.py
backend/app/api/deps.py
backend/app/api/main.py
backend/app/api/routes/__init__.py
backend/app/api/routes/items.py
backend/app/api/routes/login.py
backend/app/api/routes/private.py
backend/app/api/routes/users.py
backend/app/api/routes/utils.py
backend/app/core/__init__.py
backend/app/core/config.py
backend/app/core/db.py
backend/app/core/security.py
backend/app/crud.py
backend/app/email-templates/new_account.html
backend/app/email-templates/reset_password.html
backend/app/email-templates/test_email.html
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/pyproject.toml
backend/scripts/format.sh
backend/scripts/lint.sh
backend/scripts/prestart.sh
backend/scripts/test.sh
backend/scripts/tests-start.sh
backend/tests/__init__.py
backend/tests/api/__init__.py
backend/tests/api/routes/__init__.py
backend/tests/api/routes/test_items.py
backend/tests/api/routes/test_login.py
backend/tests/api/routes/test_private.py
backend/tests/api/routes/test_users.py
backend/tests/conftest.py
backend/tests/crud/__init__.py
backend/tests/crud/test_user.py
backend/tests/scripts/__init__.py
backend/tests/utils/__
... [302 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/main.py app/api/main.py app/api/deps.py app/api/routes/*.py
````
<details><summary>result, 18842 chars</summary>

````
from pathlib import Path

import sentry_sdk
from fastapi import FastAPI
from fastapi.routing import APIRoute
from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.core.config import settings

FRONTEND_DIR = Path(__file__).parent / "frontend"


def custom_generate_unique_id(route: APIRoute) -> str:
    return f"{route.tags[0]}-{route.name}"


if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    generate_unique_id_function=custom_generate_unique_id,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_HOST],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix=settings.API_V1_STR)
app.frontend("/", directory=FRONTEND_DIR)
from fastapi import APIRouter

from app.api.routes import items, login, private, users, utils
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(items.router)


if settings.FASTAPI_ENV == "development":
    api_router.include_router(private.router)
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
            detail="Could not validate c
... [16342 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py app/core/*.py app/initial_data.py
````
<details><summary>result, 15293 chars</summary>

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
... [12793 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/env.py app/alembic/versions/*.py scripts/prestart.sh Dockerfile pyproject.toml README.md; cat app/email-templates/*.html | sed 's/<[^>]*>/ /g' | grep -v '^ *$'
````
<details><summary>result, 24938 chars</summary>

````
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
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = get_url()
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True, compare_type=True
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    configuration = config.get_section(config.config_ini_section)
    assert configuration is not None
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, target_metadata=target_metadata, compare_type=True
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
"""Add cascade delete relationships

Revision ID: 1a31ce608336
Revises: d98dd8ec85a3
Create Date: 2024-07-31 22:24:34.447891

"""
from alembic import op
import sqlalchemy as sa
import sqlmo
... [22438 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml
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

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/user.py
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (35.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/46a0a32a-f59f-4113-b2e7-ca3fff6fc7b2/tool-results/bre7mvzmi.txt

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
cd /work/full-stack-fastapi-template; cat README.md development.md deployment.md; cat .github/workflows/pre-commit.yml .pre-commit-config.yaml; cat /work/ursus/template/ci/check-spec.sh | head -15; which lychee markdownlint-cli2
````
<details><summary>result, 19973 chars</summary>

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
... [17473 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; sed -n 30,600p tests/api/routes/test_users.py | grep -nE "def |status_code|detail" ; grep -nE "def |status_code|detail|message" tests/api/routes/test_login.py tests/api/routes/test_items.py; cat ../.github/workflows/deploy.yml ../.github/workflows/deploy-docker-compose.yml; cat ../deployment-docker-compose.md; cat ../.env >/dev/null
````
<details><summary>result, 15100 chars</summary>

````
8:def test_create_user_new_email(
24:        assert 200 <= r.status_code < 300
31:def test_get_existing_user_as_superuser(
43:    assert 200 <= r.status_code < 300
50:def test_get_non_existing_user_as_superuser(
57:    assert r.status_code == 404
58:    assert r.json() == {"detail": "User not found"}
61:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
81:    assert 200 <= r.status_code < 300
88:def test_get_existing_user_permissions_error(
99:    assert r.status_code == 403
100:    assert r.json() == {"detail": "The user doesn't have enough privileges"}
103:def test_get_non_existing_user_permissions_error(
113:    assert r.status_code == 403
114:    assert r.json() == {"detail": "The user doesn't have enough privileges"}
117:def test_create_user_existing_username(
132:    assert r.status_code == 400
136:def test_create_user_by_normal_user(
147:    assert r.status_code == 403
150:def test_retrieve_users(
172:def test_update_user_me(
183:    assert r.status_code == 200
195:def test_update_password_me(
208:    assert r.status_code == 200
231:    assert r.status_code == 200
238:def test_update_password_me_incorrect_password(
248:    assert r.status_code == 400
250:    assert updated_user["detail"] == "Incorrect password"
253:def test_update_user_me_email_exists(
267:    assert r.status_code == 409
268:    assert r.json()["detail"] == "User with this email already exists"
271:def test_update_password_me_same_password_error(
283:    assert r.status_code == 400
286:        updated_user["detail"] == "New password cannot be the same as the current one"
290:def test_register_user(client: TestClient, db: Session) -> None:
299:    assert r.status_code == 200
313:def test_register_user_already_exists_error(client: TestClient) -> None:
325:    assert r.status_code == 400
326:    assert r.json()["detail"] == "The user with this email already exists in the system"
329:def test_update_user(
343:    assert r.status_code == 200
355:def test_update_user_not_exists(
364:    assert r.status_code == 404
365:    assert r.json()["detail"] == "The user with this id does not exist in the system"
368:def test_update_user_email_exists(
387:    assert r.status_code == 409
388:    assert r.json()["detail"] == "User with this email already exists"
391:def test_delete_user_me(client: TestClient, db: Session) -> None:
411:    assert r.status_code == 200
422:def test_delete_user_me_as_superuser(
429:    assert r.status_code == 403
431:    assert response["de
... [12600 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; ls frontend/src frontend/src/*; grep -rnE "password-recovery|reset-password|skip:|limit:|minLength|min\(|readItems|readUsers|access_token|status === 40|\[401, 403\]" frontend/src --include=*.ts* | grep -v "src/client\|routeTree"; grep -niE "password|security|token|recovery|superuser|breaking" release-notes.md | head -50; ls -R packages/react-email/emails; pip list 2>/dev/null | grep -iE "fastapi|pydantic|emails" ; find / -type d \( -name fastapi -o -name emails \) -path "*site-packages*" 2>/dev/null | head
````
<details><summary>result, 9996 chars</summary>

````
frontend/src/index.css
frontend/src/main.tsx
frontend/src/routeTree.gen.ts
frontend/src/utils.ts
frontend/src/vite-env.d.ts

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
frontend/src/hooks/useAuth.ts:5:  type Body_login_login_access_token as AccessToken,
frontend/src/hooks/useAuth.ts:15:  return localStorage.getItem("access_token") !== null
frontend/src/hooks/useAuth.ts:45:    localStorage.setItem("access_token", response.data.access_token)
frontend/src/hooks/useAuth.ts:57:    localStorage.removeItem("access_token")
frontend/src/routes/signup.tsx:26:    full_name: z.string().min(1, { message: "Full Name is required" }),
frontend/src/routes/signup.tsx:29:      .min(1, { message: "Password is required" })
frontend/src/routes/signup.tsx:30:      .min(8, { message: "Password must be at least 8 characters" }),
frontend/src/routes/signup.tsx:33:      .min(1, { message: "Password confirmation is required" }),
frontend/src/routes/_layout/admin.tsx:15:      (await UsersService.readUsers({ query: { skip: 0, limit: 100 } })).data,
frontend/src/routes/_layout/admin.tsx:59:function Admin() {
frontend/src/routes/_layout/items.tsx:15:      (await ItemsService.readItems({ query: { skip: 0, limit: 100 } })).data,
frontend/src/routes/reset-password.tsx:36:      .min(1, { message: "Password is required" })
frontend/src/routes/reset-password.tsx:37:      .min(8, { message: "Password must be at least 8 characters" }),
frontend/src/routes/reset-password.tsx:40:      .min(1, { message: "Password confirmation is required" }),
frontend/src/routes/reset-password.tsx:49:export const Route = createFileRoute("/reset-password")({
frontend/src/routes/login.tsx:10:import type { Body_login_login_access_token as AccessToken } from "@/client"
frontend/src/routes/login.tsx:29:    .min(1, { message: "Password is required" })
frontend/src/routes/login.tsx:30:    .min(8, { message: "Password must be at least 8 characters" }),
frontend/src/main.tsx:19:  auth: () => localStorage.getItem("access_token") || "",
frontend/src/main.tsx:25:    
... [7496 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template; A=/root/.cache/uv/archive-v0; ls -d $A/*/*/*/site-packages/{pydantic,uvicorn,sqlmodel,emails,starlette,fastapi}-*info $A/*/{pydantic,uvicorn,sqlmodel,emails,fastapi}-*info 2>/dev/null; grep -E -A2 '^name = "(pydantic|uvicorn|sqlmodel|emails|fastapi)"$' uv.lock; P=$(ls -d $A/*/lib/python3.14/site-packages/pydantic | head -1); grep -n "def validate_email" -A75 $P/networks.py | grep -E "normalized|return|strip"; for d in $(ls -d $A/*/lib/python3.14/site-packages/{uvicorn,emails} 2>/dev/null); do echo $d; grep -rnE "HEADER_RE|Invalid HTTP header|fail_silently" $d | grep -v pyc | head -20; done; cat .fastapicloudignore .dockerignore; ls .agents .agents/*; head -30 .github/workflows/actions.lock; ls .github/zizmor.yml zizmor.yml; sed -n 55,66p backend/tests/api/routes/test_items.py
````
<details><summary>result, 14746 chars</summary>

````
/root/.cache/uv/archive-v0/2ytHcNrZEep_K2dL/fastapi-0.165.0.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib/python3.13/site-packages/fastapi-0.168.4.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib/python3.13/site-packages/pydantic-2.13.5.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib/python3.13/site-packages/starlette-1.7.0.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib64/python3.13/site-packages/fastapi-0.168.4.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib64/python3.13/site-packages/pydantic-2.13.5.dist-info
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib64/python3.13/site-packages/starlette-1.7.0.dist-info
/root/.cache/uv/archive-v0/4EHAGQMPnLMWusfX/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib/python3.12/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib/python3.12/site-packages/starlette-1.11.2.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib/python3.12/site-packages/uvicorn-0.58.0.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib64/python3.12/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib64/python3.12/site-packages/starlette-1.11.2.dist-info
/root/.cache/uv/archive-v0/4rhO4jJnPA-iJz6J/lib64/python3.12/site-packages/uvicorn-0.58.0.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib/python3.12/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib/python3.12/site-packages/starlette-1.11.2.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib/python3.12/site-packages/uvicorn-0.58.0.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib64/python3.12/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib64/python3.12/site-packages/starlette-1.11.2.dist-info
/root/.cache/uv/archive-v0/AKyowLmU_liLgbkB/lib64/python3.12/site-packages/uvicorn-0.58.0.dist-info
/root/.cache/uv/archive-v0/BcKNqUPRXTNQQDWz/lib/python3.14/site-packages/emails-1.1.3.dist-info
/root/.cache/uv/archive-v0/BcKNqUPRXTNQQDWz/lib/python3.14/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/BcKNqUPRXTNQQDWz/lib64/python3.14/site-packages/emails-1.1.3.dist-info
/root/.cache/uv/archive-v0/BcKNqUPRXTNQQDWz/lib64/python3.14/site-packages/pydantic-2.14.4.dist-info
/root/.cache/uv/archive-v0/Hy2JubieIfHA4zsG/uvicorn-0.57.0.dist-info
/root/.cache/uv/archive-v0/QVZMOLOioS9EWCXe/lib/python3.12/site-packages/pydantic-2.14.4.dist-inf
... [12246 more characters]
````
</details>

I've read the server code and tests, and I'm checking a few library behaviours in the cached sources (reading only) before writing the spec.


**13. Bash** 
````
A=/root/.cache/uv/archive-v0; grep -n "HEADER_RE" -B3 -A4 $A/bG2_zqN82UTL3djk/uvicorn/protocols/http/httptools_impl.py | head -30; F=$A/2ytHcNrZEep_K2dL/fastapi; grep -n "class OAuth2PasswordBearer" -A140 $F/security/oauth2.py | grep -nE "def make_not|401|403|raise"; E=$(ls -d $A/qYcOeEI6FnT2kaqQ/emails); sed -n 60,135p $E/backend/smtp/backend.py; P=$(ls -d $A/*/lib/python3.14/site-packages/pydantic-2.14.4.dist-info | head -1); sed -n 1395,1415p ${P%-2.14.4.dist-info}/networks.py
````
<details><summary>result, 3975 chars</summary>

````
27-from uvicorn.protocols.utils import get_client_addr, get_local_addr, get_path_with_query_string, get_remote_addr, is_ssl
28-from uvicorn.server import ServerState
29-
30:HEADER_RE = re.compile(b'[\x00-\x1f\x7f()<>@,;:\\[\\]={} \t\\\\"]')
31-HEADER_VALUE_RE = re.compile(b"[\x00-\x08\x0a-\x1f\x7f]")
32-
33-
34-def _get_status_line(status_code: int) -> bytes:
--
494-            content = [STATUS_LINE[status_code]]
495-
496-            for name, value in headers:
497:                if HEADER_RE.search(name):
498-                    raise RuntimeError("Invalid HTTP header name.")  # pragma: full coverage
499-                if HEADER_VALUE_RE.search(value):
500-                    raise RuntimeError("Invalid HTTP header value.")
501-
109:541-                raise self.make_not_authenticated_error()
            self._client = self.smtp_cls(parent=self, **self.smtp_cls_kwargs)
        return self._client

    def close(self) -> None:

        """
        Closes the connection to the email server.
        """

        if self._client:
            try:
                self._client.quit()
            except Exception:
                    if self.fail_silently:
                        return
                    raise
            finally:
                self._client = None

    def make_response(self, exception: Exception | None = None) -> SMTPResponse:
        return self.response_cls(backend=self, exception=exception)

    def retry_on_disconnect(self, func: Callable[..., SMTPResponse | None]) -> Callable[..., SMTPResponse | None]:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> SMTPResponse | None:
            try:
                return func(*args, **kwargs)
            except smtplib.SMTPServerDisconnected:
                # If server disconected, clear old client
                logger.debug('SMTPServerDisconnected, retry once')
                self.close()
                return func(*args, **kwargs)
        return wrapper

    def _send(self, **kwargs: Any) -> SMTPResponse | None:

        response = None
        try:
            client = self.get_client()
        except smtplib.SMTPException as exc:
            response = self.make_response(exception=exc)
            if not self.fail_silently:
                raise
        except IOError as exc:
            response = self.make_response(exception=SMTPConnectNetworkError.from_ioerror(exc))
            if not self.fail_silently:
                raise

        if response:
           
... [1475 more characters]
````
</details>

**14. MarkChapter** 
````
{
 "title": "Writing the spec"
}
````
<details><summary>result, 43 chars</summary>

````
Chapter marked. Continue your current work.
````
</details>

**15. Bash** 
````
git switch -q -c spec && mkdir -p docs/spec ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/
cat > .github/workflows/spec.yml <<'EOF'
# Checks that code and spec (docs/spec/) change together.
name: Spec
on: pull_request
permissions: {}
jobs:
  spec:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@v7.0.1
        with:
          fetch-depth: 0 # the check looks at every commit of the pull request
          persist-credentials: false
      - uses: taiki-e/install-action@v2
        with:
          tool: lychee@0.25.0
      - run: npm install --global markdownlint-cli2@0.25.0
      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"
        env:
          # The spec covers the server so far. Widen this when the web app is described.
          CODE: "backend compose*.yml :!*.md"
EOF
cat > AGENTS.md <<'EOF'
# Instructions for agents

Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
EOF
git add ci AGENTS.md .github/workflows/spec.yml docs/spec/README.md
git commit -qm "Set up ursus for the spec

Spec: none (setup)

mkdir -p docs/spec/product/accounts docs/spec/product/items docs/spec/product/operation docs/spec/technical
cd docs/spec
cat > product/general.md <<'EOF'
# The whole product

The server is what the web app and other programs talk to.
It manages accounts and the items that belong to them.

## Rules

### There are ordinary users and administrators

Every account is one of the two.
What only an administrator may do is refused to everybody else.

### Using an account needs a sign-in token

A request that needs a signed-in person and carries no token is refused with status 401.
A token that is forged or has expired is refused with status 403.
The token of an account that is switched off is refused with status 400.

### Changes to an account count at once

Switching an account off, or giving or taking administrator rights, applies from the next request, also for tokens that were issued before.
EOF
cat > product/accounts/general.md <<'EOF'
# Accounts

## Goals

As a person I want an account of my own, so that I can use the product under my name.

## Rules

### An account is known by its email address

No two accounts have the same email address written the same way.
An address has at most 255 characters.
The full name is optional and has at most 255 characters.

### Passwords are never shown by the server's answers

No answer about an account contains its password or anything derived from it.

### A chosen password has 8 to 128 characters

This applies when somebody signs up, changes their own password or resets it, and when an administrator creates an account.
EOF
cat > product/accounts/sign-up-and-sign-in.md <<'EOF'
# Signing up and signing in

## Rules

### Anybody can sign up


... [11447 more characters]
````
<details><summary>result, 241 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
  main
* spec
````
</details>

**16. Bash** 
````
python3 -I - <<'EOF'
def sub(f, a, b):
    p = "docs/spec/product/" + f
    s = open(p).read()
    assert a in s, a
    open(p, "w").write(s.replace(a, b))
sub("accounts/general.md", "### Passwords are never shown by the server's answers\n\nNo answer about an account contains its password or anything derived from it.",
    "### Account details never include the password\n\nThe details of an account that the server returns hold neither its password nor anything derived from it.")
sub("accounts/general.md", "### A chosen password has 8 to 128 characters\n\nThis applies when somebody signs up, changes their own password or resets it, and when an administrator creates an account.",
    "### Passwords for new accounts, own changes and resets have 8 to 128 characters\n\nThis applies when somebody signs up, changes their own password or resets it, and when an administrator creates an account.")
sub("accounts/sign-up-and-sign-in.md", "### A sign-in lasts 8 days\n\nWhoever runs the server can set another duration.\nAfter that the person signs in again.",
    "### A sign-in token expires after 8 days\n\nWhoever runs the server can set another duration.\nAfter that the person has to sign in again.")
sub("accounts/passwords.md", "Once the account has another email address,", "While the account has another email address,")
sub("operation/running.md", "This needs no sign-in and applies none of the checks of signing up.",
    "This needs no sign-in, and neither the length of the password nor the form of the address is checked.")
sub("items/items.md", "### A user's list shows their own items", "### An ordinary user's list shows their own items")
p = "docs/spec/open.md"; s = open(p).read()
for a, b in [('"A user\'s list shows their own items"', '"An ordinary user\'s list shows their own items"'),
             ('"A chosen password has 8 to 128 characters" leaves', '"Passwords for new accounts, own changes and resets have 8 to 128 characters" leaves')]:
    assert a in s; s = s.replace(a, b)
open(p, "w").write(s)
EOF
git add docs/spec && git commit -qm "Add the first spec of the server

Code: none (first spec)
````
<details><summary>result, 470 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
 docs/spec/technical/data-and-security.md          | 22 +++++++
 docs/spec/technical/general.md                    | 32 ++++++++++
 17 files changed, 463 insertions(+)
1c8ae47 Add the first spec of the server
1334fa3 Set up ursus for the spec
````
</details>

Branch `spec` has two commits: the setup, then the first spec of `backend/` (accounts, sign-in, passwords, user management, items, running it, technical); the web app isn't described.
**Answer first, in `docs/spec/open.md`:** any signed-in user can read any item by ID (a test expects refusal), and ordinary users are told the count of everybody's items.
It has 9 questions about behavior and 1 to confirm guessed goals and reasons; the spec check fails only because these are open.
Rechecking more than 20 sentences against the code, I found 3 wrong and fixed them.
Nothing in the server or its tests was run; library behavior comes from reading code, including the likely broken recovery-email preview.
Not asked: `null` in some updates likely causes server errors, as may a reset token used to sign in; a deleted user's token gets 404; page sizes and sign-in attempts are unlimited.
Also: validation errors likely echo a rejected password, and local Docker Compose email links point to port 5173 instead of 8000.
CI: `.github/workflows/spec.yml` checks `backend` and the Compose files; it isn't in `actions.lock`, and I didn't run `zizmor` on it.
