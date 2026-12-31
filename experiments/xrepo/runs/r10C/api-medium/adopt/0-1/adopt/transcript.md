# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Server in backend/ only; template at /work/ursus/template. Web app later. Branch `spec`. No one available to answer questions."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git status -sb; git log --oneline | head -20; ls -a; ls -a /work/ursus /work/ursus/template; find /work/ursus/template -type f; git ls-files backend; ls .github/workflows; ls docs 2>/dev/null
````
<details><summary>result (error), 3006 chars</summary>

````
Exit code 2
## main
0931a77 Start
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
/work/ursus:
.
..
template

/work/ursus/template:
.
..
ci
docs
skills
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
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
backend/tests/conf
... [506 more characters]
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; cd /work/full-stack-fastapi-template; ls .claude .claude/skills .agents .agents/skills; cat AGENTS.md CLAUDE.md 2>/dev/null; cat .pre-commit-config.yaml .github/workflows/pre-commit.yml .gitattributes
````
<details><summary>result, 17297 chars</summary>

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
... [14797 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/api/deps.py app/api/main.py app/api/routes/*.py
````
<details><summary>result, 17884 chars</summary>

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
import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlmodel import col, func, select

from app.api.deps import CurrentUser, SessionDep
from app.models import Item, ItemCreate, ItemPublic, ItemsPublic, ItemUpdate, Message

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=ItemsPublic)
def read_items(
    sessio
... [15384 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/core/*.py app/crud.py app/models.py app/utils.py app/main.py app/initial_data.py
````
<details><summary>result, 16251 chars</summary>

````
import warnings
from typing import Literal, Self

from pydantic import (
    EmailStr,
    HttpUrl,
    PostgresDsn,
    computed_field,
    field_validator,
    model_validator,
)
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        # Use top level .env file (one level above ./backend/)
        env_file="../.env",
        env_ignore_empty=True,
        extra="ignore",
    )
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str
    # 60 minutes * 24 hours * 8 days = 8 days
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
    FRONTEND_HOST: str = "http://localhost:5173"
    FASTAPI_ENV: Literal["development"] | None = None

    PROJECT_NAME: str
    SENTRY_DSN: HttpUrl | None = None
    DATABASE_URL: PostgresDsn

    @field_validator("DATABASE_URL", mode="before")
    @classmethod
    def _use_psycopg_driver(cls, value: str | PostgresDsn) -> str:
        database_url = str(value)
        for scheme in ("postgres://", "postgresql://"):
            if database_url.startswith(scheme):
                return database_url.replace(scheme, "postgresql+psycopg://", 1)
        return database_url

    SMTP_TLS: bool = True
    SMTP_SSL: bool = False
    SMTP_PORT: int = 587
    SMTP_HOST: str | None = None
    SMTP_USER: str | None = None
    SMTP_PASSWORD: str | None = None
    EMAILS_FROM_EMAIL: EmailStr | None = None
    EMAILS_FROM_NAME: str | None = None

    @model_validator(mode="after")
    def _set_default_emails_from(self) -> Self:
        if not self.EMAILS_FROM_NAME:
            self.EMAILS_FROM_NAME = self.PROJECT_NAME
        return self

    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48

    @computed_field  # type: ignore[prop-decorator]
    @property
    def emails_enabled(self) -> bool:
        return bool(self.SMTP_HOST and self.EMAILS_FROM_EMAIL)

    EMAIL_TEST_USER: EmailStr = "test@example.com"
    FIRST_SUPERUSER: EmailStr
    FIRST_SUPERUSER_PASSWORD: str

    def _check_default_secret(self, var_name: str, value: str | None) -> None:
        if value == "changethis":
            message = (
                f'The value of {var_name} is "changethis", '
                "for security, please change it, at least for deployments."
            )
            if self.FASTAPI_ENV == "development":
                warnings.warn(message, stacklevel=1)
            else:
                raise ValueError(message)

    @model_validator(mode="after")
    def _enforce_non_defa
... [13751 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml backend/Dockerfile backend/scripts/*.sh backend/pyproject.toml pyproject.toml
````
<details><summary>result, 13266 chars</summary>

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
... [10766 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/README.md development.md deployment.md; head -80 README.md
````
<details><summary>result, 17462 chars</summary>

````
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

The setup is also already configured so you can run the tests through the VS Code Python tests tab.

## Full Stack with Docker Compose

To run the backend and built frontend in Docker Compose:

```console
$ docker compose run --rm backend bash scripts/prestart.sh
$ docker compose watch
```

The application is available at `http://localhost:8000`.

### Docker Compose Override

The `compose.override.yml` file contains local settings for published ports, source synchronization, automatic image rebuilds, and backend reloads. Docker Compose applies it automatically when you run `docker compose` without an explicit file list.

To open a shell in the backend container:

```console
$ docker compose exec backend bash
```

## Backend Tests

To test the backend from the `backend` directory, run:

```console
$ uv run bash scripts/test.sh
```

The tests run with Pytest. Modify existing tests or add new ones in `./backend/tests/`.

If you use GitHub Actions, the tests will run automatically.

### Test a Running Stack

If your stack is already up and you just want to run the tests, you can use:

```bash
docker compose exec backend bash scripts/tests-start.sh
```

The `/app/backend/scripts/tests-start.sh` script calls `pytest`. If you need to pass extra arguments to `pytest`, you can pass the
... [14962 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/*.py
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (36.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/4af8c004-364e-4940-ad52-47b67bc9bf00/tool-results/bl2rtqwnr.txt

Preview (start and end):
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
[… 34.9KB omitted …]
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
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat alembic/env.py alembic/versions/*.py; cat email-templates/*.html | sed 's/<[^>]*>/ /g' | tr -s ' \n' | head -40; grep -o '{{[^}]*}}' email-templates/*.html
````
<details><summary>result, 17124 chars</summary>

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
... [14624 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend/tests; cat conftest.py api/routes/test_items.py api/routes/test_private.py
````
<details><summary>result, 7032 chars</summary>

````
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
) -> None:
    item = create_random_item(db)
    response = client.get(
        f"{settings.API_V1_STR}/items/{item.id}",
        headers=superuser_token_headers,
    )
    assert response.status_code == 200
    content = response.json()
    assert content["title"] == item.title
    assert content["description"] == item.description
    assert content["id"] == str(item.id)
    assert content["owner_id"] == str(item.owner_id)


def test_read_item_not_found(
    client: TestClient, superuser_token_he
... [4532 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend/tests; cat api/routes/test_users.py
````
<details><summary>result, 16866 chars</summary>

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
... [14366 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend/tests; cat api/routes/test_login.py crud/test_user.py; cd ../..; cat .github/workflows/deploy.yml .github/workflows/test-backend.yml; cat deployment-docker-compose.md; cat .env.example frontend/.env 2>/dev/null
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 1
from unittest.mock import patch

from fastapi.testclient import TestClient
from pwdlib.hashers.bcrypt import BcryptHasher
from sqlmodel import Session

from app.core.config import settings
from app.core.security import get_password_hash, verify_password
from app.crud import create_user
from app.models import User, UserCreate
from app.utils import generate_password_reset_token
from tests.utils.user import user_authentication_headers
from tests.utils.utils import random_email, random_lower_string


def test_get_access_token(client: TestClient) -> None:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": settings.FIRST_SUPERUSER_PASSWORD,
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    tokens = r.json()
    assert r.status_code == 200
    assert "access_token" in tokens
    assert tokens["access_token"]


def test_get_access_token_incorrect_password(client: TestClient) -> None:
    login_data = {
        "username": settings.FIRST_SUPERUSER,
        "password": "incorrect",
    }
    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=login_data)
    assert r.status_code == 400


def test_use_access_token(
    client: TestClient, superuser_token_headers: dict[str, str]
) -> None:
    r = client.post(
        f"{settings.API_V1_STR}/login/test-token",
        headers=superuser_token_headers,
    )
    result = r.json()
    assert r.status_code == 200
    assert "email" in result


def test_recovery_password(
    client: TestClient, normal_user_token_headers: dict[str, str]
) -> None:
    with (
        patch("app.core.config.settings.SMTP_HOST", "smtp.example.com"),
        patch("app.core.config.settings.SMTP_USER", "admin@example.com"),
    ):
        email = "test@example.com"
        r = client.post(
            f"{settings.API_V1_STR}/password-recovery/{email}",
            headers=normal_user_token_headers,
        )
        assert r.status_code == 200
        assert r.json() == {
            "message": "If that email is registered, we sent a password recovery link"
        }


def test_recovery_password_user_not_exits(
    client: TestClient, normal_user_token_headers: dict[str, str]
) -> None:
    email = "jVgQr@example.com"
    r = client.post(
        f"{settings.API_V1_STR}/password-recovery/{email}",
        headers=normal_user_token_headers,
    )
    # Should return 200 with generic message to prevent email enumeration attacks
    assert r.statu
... [7539 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; which lychee markdownlint-cli2; head -30 .github/workflows/actions.lock; cat .github/workflows/guard-dependencies.yml .github/dependabot.yml .github/zizmor.yml zizmor.yml 2>/dev/null; cat .github/workflows/test-backend.yml .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml; cat .github/workflows/detect-conflicts.yml | head -20
````
<details><summary>result, 11516 chars</summary>

````
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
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
name: Guard Dependencies

on:
  schedule:
    - cron: "27 * * * *"

permissions:
  contents: read
  issues: write
  pull-requests: write

jobs:
  check-author:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Check if author is org member or allowed bot
        uses: actions/github-script@v9.0.0
        with:
          script: |
            const botAllowlist = new Set(['dependabot[bot]']);
            const orgAuthorAssociations = new Set(['MEMBER', 'OWNER']);
            const dependencyFiles = new Set([
              'pyproject.toml',
              'backend/pyproject.toml',
              'uv.lock',
              'package.json',
              'frontend/package.json',
              'packages/react-email/package.json',
              'bun.lock',
            ]);

            const pullRequests = await github.paginate(github.rest.pulls.list, {
              owner: context.repo.owner,
              repo: context.repo.repo,
              state: 'open',
              base: 'master',
              per_page: 100,
            });

            for (const pr of pullRequests) {
              const author = pr.user.login;
              const assoc = pr.author_association;

              con
... [9016 more characters]
````
</details>

I've read the server and its tests. Next I'm settling what goes into the spec and what becomes a question, then writing the files.


**14. Bash** 
````
cat .fastapicloudignore .dockerignore backend/.dockerignore; grep -rn "password-recovery-html\|read_item\b" backend/tests; grep -rn "items/\|readItem\b" frontend/src --include=*.tsx | head
````
<details><summary>result, 329 chars</summary>

````
.env
!backend/app/frontend/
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
# Python
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.venv
backend/tests/api/routes/test_items.py:27:def test_read_item(
````
</details>

**15. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/check-spec.sh /work/ursus/template/ci/spec.markdownlint.json ci/ && cat > .github/workflows/spec.yml <<'EOF'
name: Spec
on: pull_request
permissions:
  contents: read
jobs:
  spec:
    runs-on: ubuntu-latest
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
          # What the spec describes so far. Add the web app when it has its spec.
          CODE: "backend .env compose.yml compose.deploy.yml :!*.md"
EOF
cat > AGENTS.md <<'EOF'
# Instructions for agents

Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
EOF
git add AGENTS.md ci docs/spec/README.md .github/workflows/spec.yml && git commit -q -m "Set up the spec and its check

Spec: none (setup)
mkdir -p docs/spec/product docs/spec/technical
cat > docs/spec/product/general.md <<'EOF'
# The product as a whole

## Rules

### There are users and superusers

Every account is either a regular user or a superuser.
Superusers manage accounts and may see, change and delete what others own.
A change of this right counts from the account's next request.

### Using the product needs a signed-in account

A request is refused unless it comes with a valid sign-in of an account that still exists and is active.
Open to everybody are: creating one's own account, signing in, asking for and using a password reset link, the check whether the server is up, and the description of the programming interface.
In development, creating accounts through the development shortcut is open too.

### Other programs use the same interface as the web app

Everything the server offers for accounts, sign-in and items is reachable below the address `/api/v1`.
Its description and its interactive documentation pages are public, also in a deployment.

### Browsers admit only the web app's address

A web page from another address than the server's own can read the server's answers only if it comes from the configured address of the web app.
EOF
cat > docs/spec/product/accounts.md <<'EOF'
# Accounts

## Goals

As a person, I want to open an account myself and keep it up to date, so that I can use the product without asking anyone.

As a superuser, I want to manage who has an account and what they may do, so that I stay in control of the product.

## Rules

### Anyone can create an account

It needs an email address and a password, and may have a name.
The address is not confirmed.
The new account is ac
... [10287 more characters]
````
<details><summary>result (error), 239 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

Only the open questions are left in the check. Now I'll verify every rule against the code line by line, before committing.


**16. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app && grep -n "" api/deps.py api/main.py main.py crud.py | grep -v ':$'; grep -n "" api/routes/users.py api/routes/items.py api/routes/login.py api/routes/private.py api/routes/utils.py core/config.py core/security.py models.py utils.py | grep -v -E ':[0-9]+:\s*("""|\)|)$'; cat ../scripts/prestart.sh
````
<details><summary>result, 2240 chars</summary>

````
<persisted-output>
Output too large (43.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/4af8c004-364e-4940-ad52-47b67bc9bf00/tool-results/b76j0yz04.txt

Preview (start and end):
api/deps.py:1:from collections.abc import Generator
api/deps.py:2:from typing import Annotated
api/deps.py:4:import jwt
api/deps.py:5:from fastapi import Depends, HTTPException, status
api/deps.py:6:from fastapi.security import OAuth2PasswordBearer
api/deps.py:7:from jwt.exceptions import InvalidTokenError
api/deps.py:8:from pydantic import ValidationError
api/deps.py:9:from sqlmodel import Session
api/deps.py:11:from app.core import security
api/deps.py:12:from app.core.config import settings
[… 42KB omitted …]
utils.py:92:    html_content = render_email_template(
utils.py:93:        template_name="new_account.html",
utils.py:94:        context={
utils.py:95:            "project_name": settings.PROJECT_NAME,
utils.py:96:            "username": username,
utils.py:97:            "password": password,
utils.py:98:            "email": email_to,
utils.py:99:            "link": settings.FRONTEND_HOST,
utils.py:100:        },
utils.py:102:    return EmailData(html_content=html_content, subject=subject)
utils.py:105:def generate_password_reset_token(email: str) -> str:
utils.py:106:    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
utils.py:107:    now = datetime.now(UTC)
utils.py:108:    expires = now + delta
utils.py:109:    exp = expires.timestamp()
utils.py:110:    encoded_jwt = jwt.encode(
utils.py:111:        {"exp": exp, "nbf": now, "sub": email},
utils.py:112:        settings.SECRET_KEY,
utils.py:113:        algorithm=security.ALGORITHM,
utils.py:115:    return encoded_jwt
utils.py:118:def verify_password_reset_token(token: str) -> str | None:
utils.py:119:    try:
utils.py:120:        decoded_token = jwt.decode(
utils.py:121:            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
utils.py:123:        return str(decoded_token["sub"])
utils.py:124:    except InvalidTokenError:
utils.py:125:        return None
#! /usr/bin/env bash

set -e
set -x

# Run migrations
alembic upgrade head

# Create initial data in DB
python app/initial_data.py
</persisted-output>
````
</details>

**17. Bash** 
````
grep -n -E 'router\.|Depends|raise|status_code|detail=|is_superuser|is_active|offset|limit|count|send_email|emails_enabled|delete|get_password_hash|verify_password|model_dump|owner|session.get\(' api/routes/*.py api/deps.py
````
<details><summary>result, 10347 chars</summary>

````
api/routes/items.py:13:@router.get("/", response_model=ItemsPublic)
api/routes/items.py:15:    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
api/routes/items.py:21:    if current_user.is_superuser:
api/routes/items.py:22:        count_statement = select(func.count()).select_from(Item)
api/routes/items.py:23:        count = session.exec(count_statement).one()
api/routes/items.py:25:            select(Item).order_by(col(Item.created_at).desc()).offset(skip).limit(limit)
api/routes/items.py:29:        count_statement = select(func.count()).select_from(Item)
api/routes/items.py:30:        count = session.exec(count_statement).one()
api/routes/items.py:33:            .where(Item.owner_id == current_user.id)
api/routes/items.py:35:            .offset(skip)
api/routes/items.py:36:            .limit(limit)
api/routes/items.py:41:    return ItemsPublic(data=items_public, count=count)
api/routes/items.py:44:@router.get("/{id}", response_model=ItemPublic)
api/routes/items.py:49:    item = session.get(Item, id)
api/routes/items.py:51:        raise HTTPException(status_code=404, detail="Item not found")
api/routes/items.py:55:@router.post("/", response_model=ItemPublic)
api/routes/items.py:62:    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
api/routes/items.py:69:@router.put("/{id}", response_model=ItemPublic)
api/routes/items.py:80:    item = session.get(Item, id)
api/routes/items.py:82:        raise HTTPException(status_code=404, detail="Item not found")
api/routes/items.py:83:    if not current_user.is_superuser and (item.owner_id != current_user.id):
api/routes/items.py:84:        raise HTTPException(status_code=403, detail="Not enough permissions")
api/routes/items.py:85:    update_dict = item_in.model_dump(exclude_unset=True)
api/routes/items.py:93:@router.delete("/{id}")
api/routes/items.py:94:def delete_item(
api/routes/items.py:100:    item = session.get(Item, id)
api/routes/items.py:102:        raise HTTPException(status_code=404, detail="Item not found")
api/routes/items.py:103:    if not current_user.is_superuser and (item.owner_id != current_user.id):
api/routes/items.py:104:        raise HTTPException(status_code=403, detail="Not enough permissions")
api/routes/items.py:105:    session.delete(item)
api/routes/items.py:107:    return Message(message="Item deleted successfully")
api/routes/login.py:4:from fastapi import APIRouter, Depends, HTTPException
api/routes/login.py:16:    send_email,
api
... [7847 more characters]
````
</details>

**18. Bash** 
````
grep -n -E 'length|is_active|is_superuser|class |created_at|cascade|CASCADE|unique' models.py; grep -n -E 'EXPIRE|changethis|development|def emails_enabled|SMTP_HOST and|raise|warn|SENTRY' core/config.py main.py api/main.py; grep -n -E 'DUMMY|verify|updated_password|is_superuser' crud.py core/db.py; grep -n -E 'Hasher|ALGORITHM' core/security.py; grep -n -E 'link|sentry|openapi|allow_origins|include_router' main.py utils.py
````
<details><summary>result, 4654 chars</summary>

````
13:class UserBase(SQLModel):
14:    email: EmailStr = Field(unique=True, index=True, max_length=255)
15:    is_active: bool = True
16:    is_superuser: bool = False
17:    full_name: str | None = Field(default=None, max_length=255)
21:class UserCreate(UserBase):
22:    password: str = Field(min_length=8, max_length=128)
25:class UserRegister(SQLModel):
26:    email: EmailStr = Field(max_length=255)
27:    password: str = Field(min_length=8, max_length=128)
28:    full_name: str | None = Field(default=None, max_length=255)
32:class UserUpdate(SQLModel):
33:    email: EmailStr | None = Field(default=None, max_length=255)
34:    is_active: bool | None = None
35:    is_superuser: bool | None = None
36:    full_name: str | None = Field(default=None, max_length=255)
37:    password: str | None = Field(default=None, max_length=128)
40:class UserUpdateMe(SQLModel):
41:    full_name: str | None = Field(default=None, max_length=255)
42:    email: EmailStr | None = Field(default=None, max_length=255)
45:class UpdatePassword(SQLModel):
46:    current_password: str = Field(min_length=8, max_length=128)
47:    new_password: str = Field(min_length=8, max_length=128)
50:# Database model, database table inferred from class name
51:class User(UserBase, table=True):
54:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
55:    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
59:class UserPublic(UserBase):
61:    created_at: datetime | None = None
64:class UsersPublic(SQLModel):
70:class ItemBase(SQLModel):
71:    title: str = Field(min_length=1, max_length=255)
72:    description: str | None = Field(default=None, max_length=255)
76:class ItemCreate(ItemBase):
81:class ItemUpdate(SQLModel):
82:    title: str | None = Field(default=None, min_length=1, max_length=255)
83:    description: str | None = Field(default=None, max_length=255)
86:# Database model, database table inferred from class name
87:class Item(ItemBase, table=True):
89:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
91:        foreign_key="user.id", nullable=False, ondelete="CASCADE"
97:class ItemPublic(ItemBase):
100:    created_at: datetime | None = None
103:class ItemsPublic(SQLModel):
109:class Message(SQLModel):
114:class Token(SQLModel):
120:class TokenPayload(SQLModel):
124:class NewPassword(SQLModel):
126:    new_password: str = Field(min_length=8, max_length=128)
core/config.py:1:import warnings
core/config.py:25:    ACCESS_TOK
... [2154 more characters]
````
</details>

**19. Bash** 
````
cd /work/full-stack-fastapi-template && sed -i 's/and the description of the programming interface\./the description of the programming interface, and the pages of the web app itself./' docs/spec/product/general.md && sed -i 's/^### Users manage only their own account/### Regular users manage only their own account/' docs/spec/product/accounts.md && ls packages/react-email && cat > /tmp/spec-evidence.txt <<'EOF'
Paths under backend/app unless said otherwise.
product/general
 roles; next request: models.py:16, api/deps.py:41,53
 signed-in needed / open list: api/deps.py:41-45; api/routes/users.py:146; login.py:23,53,77; utils.py:29; private.py:23; main.py:23,36
 /api/v1, docs public: main.py:23,35 (docs not disabled)
 browser origin: main.py:27-33
product/accounts
 sign-up: models.py:15-16,25-28; users.py:146-159
 one per address: models.py:14; users.py:61,90,151,204
 lengths: models.py:14,17,22,27,47,126
 own account: users.py:81-100,103-122,124,132,169-177; models.py:40-42
 superusers: users.py:32,54,162,182,214; models.py:37; no self delete users.py:137,224
 items go: models.py:55,91; users.py:228
 welcome mail: users.py:69-77; utils.py:89-102; email-templates/new_account.html
 list: users.py:37-51
product/sign-in
 login, 8 days: login.py:23-42; core/config.py:25
 same answer: login.py:34; crud.py:46-54
 deactivated: login.py:35,89; deps.py:44
 sessions stay: deps.py:30-46
 reset: login.py:53-97; utils.py:73,105-109; config.py:57
product/items
 fields: models.py:71-72,82-83
 owner: items.py:62; models.py:81-83
 change/delete: items.py:83,85,103,105
 list: items.py:15-41
product/operation
 first superuser: core/db.py:23-33; ../scripts/prestart.sh
 changethis: core/config.py:67-90
 email: config.py:61-62; users.py:69; api/routes/utils.py:11-26
 health: api/routes/utils.py:29-31
 sentry: main.py:18-19
 shortcut: api/main.py:13; private.py:23-36
technical
 postgres: core/config.py:31; ../../compose.yml
 hosting, https: ../../deployment.md, deployment-docker-compose.md, compose.deploy.yml
 data kept: ../scripts/prestart.sh; alembic/versions
 settings: core/config.py:14-20; ../../development.md (.env section)
 migrations: ../README.md (Migrations); UUIDs: models.py:52,88
 tokens: core/security.py:22-26; hashes: security.py:11-16, crud.py:52-58; dummy: crud.py:42-50
 email layouts: ../README.md (Email Templates); ../../packages/react-email
EOF
sh ci/check-spec.sh main; git status --short; git add docs/spec && git commit -q -m "Describe the server in the first spec

Code: none (first spec)
````
<details><summary>result, 1751 chars</summary>

````
biome.json
emails
package.json
tsconfig.json
ui
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
?? docs/spec/open.md
?? docs/spec/product/
?? docs/spec/technical/
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
37860e4 Describe the server in the first spec
 docs/spec/open.md              | 73 ++++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md  | 55 +++++++++++++++++++++++++++++++
 docs/spec/product/general.md   | 24 ++++++++++++++
 docs/spec/product/items.md     | 27 ++++++++++++++++
 docs/spec/product/operation.md | 39 ++++++++++++++++++++++
 docs/spec/product/sign-in.md   | 29 +++++++++++++++++
 docs/spec/technical/email.md   |  8 +++++
 docs/spec/technical/general.md | 26 +++++++++++++++
 docs/spec/technical/sign-in.md | 16 +++++++++
 9 files changed, 297 insertions(+)
8077f49 Set up the spec and its check
 .github/workflows/spec.yml | 21 +++++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 5 files changed, 126 insertions(+)
````
</details>

Branch `spec` has two local commits (setup, then the spec); no code changed and nothing was run or pushed.
**Described:** the server's accounts, sign-in and password recovery, items, operation and technical choices. **Not yet:** the web app and email wording.
**Checked:** 2 sentences were wrong and are fixed; the spec check now fails only on the open questions, so CI stays red until you answer them.
**Fix first:** any signed-in user can read any item by its ID, and regular users are told the total number of everybody's items.
**Also in [open.md](docs/spec/open.md):** reusable reset links, short or empty passwords, superuser self-demotion, revealed addresses, capitals in emails, a likely broken reset preview.
**Unsure:** goals and most reasons are partly or wholly guesses (last question there); library behaviour, such as mail send failures, is unverified.
**Not asked there:** explicit nulls or negative paging likely cause server errors; Compose drops SMTP port/TLS settings; GitHub deploy's setup step reads `.env`, so `changethis` only warns.
**Setup:** the check covers `backend/`, `.env` and two Compose files; I added `AGENTS.md`, and did not update `actions.lock` for the new workflow (`gh actions-lock` does that).
