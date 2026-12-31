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
cd /work/full-stack-fastapi-template; git status --short; git branch -a; git log --oneline | head -15; ls -a . docs .claude ci .github/workflows /work/ursus/template /work/ursus/template/*/ /work/ursus/template/docs/spec; git ls-files backend | grep -v lock
````
<details><summary>result, 3049 chars</summary>

````
* main
7a48de7 Start
ls: cannot access 'docs': No such file or directory
ls: cannot access 'ci': No such file or directory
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

.github/workflows:
.
..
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

/work/ursus/template:
.
..
ci
docs
skills

/work/ursus/template/ci/:
.
..
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs/:
.
..
spec

/work/ursus/template/docs/spec:
.
..
README.md

/work/ursus/template/skills/:
.
..
ursus-adopt
ursus-audit
ursus-sync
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
backend/scripts/prestart
... [549 more characters]
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; 
````
<details><summary>result, 10789 chars</summary>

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
... [8289 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/main.py app/api/main.py app/api/deps.py app/api/routes/*.py app/crud.py app/models.py
````
<details><summary>result, 24768 chars</summary>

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
... [22268 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/core/*.py app/utils.py app/initial_data.py app/backend_pre_start.py scripts/*.sh Dockerfile alembic.ini app/alembic/env.py app/alembic/versions/*.py
````
<details><summary>result (error), 10040 chars</summary>

````
Exit code 1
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
    def _enfo
... [7540 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml backend/README.md backend/pyproject.toml .github/workflows/test-backend.yml
````
<details><summary>result, 17835 chars</summary>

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
... [15335 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md development.md deployment.md CONTRIBUTING.md; ls CLAUDE.md AGENTS.md */AGENTS.md */CLAUDE.md; ls -la .claude/skills .agents .agents/*
````
<details><summary>result, 17153 chars</summary>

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
... [14653 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/*.py; cat app/email-templates/*.html | sed 's/<[^>]*>//g' | grep -v '^\s*$'
````
<details><summary>result, 1428 chars</summary>

````
<persisted-output>
Output too large (44.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/ccf58a8c-5d10-48ea-8f31-e42ef99adf15/tool-results/bjydt38rx.txt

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
[… 42.7KB omitted …]
﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿{{ project_name }}Test emailHi,This is a test email from {{ project_name }}. If you&#x27;re reading it, email delivery is configured correctly.Sent to{{ email }}If you weren&#x27;t expecting this email, you can safely ignore it.© 2026 {{ project_name }}. All rights reserved.
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/core/security.py | tail -8; cat app/utils.py app/initial_data.py app/backend_pre_start.py scripts/*.sh Dockerfile app/alembic/env.py
````
<details><summary>result (error), 9254 chars</summary>

````
Exit code 1
def verify_password(
    plain_password: str, hashed_password: str
) -> tuple[bool, str | None]:
    return password_hash.verify_and_update(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    return password_hash.hash(password)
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
 
... [6754 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/alembic/versions/1a31* app/alembic/versions/9c0a* app/alembic/versions/d98d* | head -90; ls app app/frontend 2>&1; cat ../.gitignore .gitignore .dockerignore ../.dockerignore
````
<details><summary>result, 3362 chars</summary>

````
"""Add cascade delete relationships

Revision ID: 1a31ce608336
Revises: d98dd8ec85a3
Create Date: 2024-07-31 22:24:34.447891

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '1a31ce608336'
down_revision = 'd98dd8ec85a3'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.alter_column('item', 'owner_id',
               existing_type=sa.UUID(),
               nullable=False)
    op.drop_constraint('item_owner_id_fkey', 'item', type_='foreignkey')
    op.create_foreign_key(None, 'item', 'user', ['owner_id'], ['id'], ondelete='CASCADE')
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_constraint('item_owner_id_fkey', 'item', type_='foreignkey')
    op.create_foreign_key('item_owner_id_fkey', 'item', 'user', ['owner_id'], ['id'])
    op.alter_column('item', 'owner_id',
               existing_type=sa.UUID(),
               nullable=True)
    # ### end Alembic commands ###
"""Add max length for string(varchar) fields in User and Items models

Revision ID: 9c0a54914c78
Revises: e2412789c190
Create Date: 2024-06-17 14:42:44.639457

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = '9c0a54914c78'
down_revision = 'e2412789c190'
branch_labels = None
depends_on = None


def upgrade():
    # Adjust the length of the email field in the User table
    op.alter_column('user', 'email',
               existing_type=sa.String(),
               type_=sa.String(length=255),
               existing_nullable=False)

    # Adjust the length of the full_name field in the User table
    op.alter_column('user', 'full_name',
               existing_type=sa.String(),
               type_=sa.String(length=255),
               existing_nullable=True)

    # Adjust the length of the title field in the Item table
    op.alter_column('item', 'title',
               existing_type=sa.String(),
               type_=sa.String(length=255),
               existing_nullable=False)

    # Adjust the length of the description field in the Item table
    op.alter_column('item', 'description',
               existing_type=sa.String(),
               type_=sa.String(length=255),
               existing_nullable=True)


def downgrade():
    # Revert the length of the email field
... [862 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/utils/*.py tests/api/routes/test_login.py tests/api/routes/test_items.py
````
<details><summary>result, 15432 chars</summary>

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
    user_in = Us
... [12932 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/test_users.py tests/crud/test_user.py tests/api/routes/test_private.py
````
<details><summary>result, 22290 chars</summary>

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
... [19790 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; cat deployment-docker-compose.md .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml .github/workflows/pre-commit.yml .pre-commit-config.yaml; python3 -c "import re,sys;[print(f, re.sub(r'<[^>]*>|[\u200b-\u200f\ufeff\xa0\u00ad\u034f]','',open(f).read()).split()) for f in ['backend/app/email-templates/new_account.html','backend/app/email-templates/reset_password.html']]"
````
<details><summary>result, 15882 chars</summary>

````
# FastAPI Project - Docker Compose Deployment

You can deploy the project to your own remote server with Docker Compose. The deployment configuration includes Traefik to handle HTTPS and route incoming traffic to the application.

## Preparation

* Have a remote server ready and available.
* Configure DNS records pointing to the server for the application domain and any supporting service subdomains you want to expose, such as `fastapi-project.example.com` and `adminer.fastapi-project.example.com`.
* Install and configure [Docker](https://docs.docker.com/engine/install/) on the remote server (Docker Engine, not Docker Desktop).

## Copy the Code

```bash
rsync -av --exclude=".git/" --filter=":- .gitignore" ./ root@your-server.example.com:/root/code/app/
```

The `--filter=":- .gitignore"` option tells `rsync` to use the same ignore rules as Git, excluding files such as the Python virtual environment.

## Configure the Application

### Environment Variables

Set the application domain, project name, and first superuser email:

```bash
export DOMAIN=fastapi-project.example.com
export PROJECT_NAME="Full Stack FastAPI Project"
export FIRST_SUPERUSER=admin@example.com
```

You can also configure these environment variables as needed:

* `SMTP_HOST`: The SMTP server host from your email provider.
* `SMTP_USER`: The SMTP server user.
* `EMAILS_FROM_EMAIL`: The email account used to send emails.
* `SENTRY_DSN`: The DSN for Sentry.

### Secrets

Generate and set secure values for the database password, token signing key, and first superuser password:

```bash
export POSTGRES_PASSWORD="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
export FIRST_SUPERUSER_PASSWORD="$(python -c 'import secrets; print(secrets.token_urlsafe(32))')"
```

To use an authenticated email provider, also set `SMTP_PASSWORD`.

## Deploy

```bash
cd /root/code/app/
docker compose -f compose.yml -f compose.deploy.yml build
docker compose -f compose.yml -f compose.deploy.yml run --rm backend bash scripts/prestart.sh
docker compose -f compose.yml -f compose.deploy.yml up -d
```

The `compose.deploy.yml` file adds HTTPS and automatic certificate handling to the shared `compose.yml` configuration. Explicitly listing both files excludes the local settings from `compose.override.yml`.

The backend Docker image builds the frontend, so the server does not need Bun or prebuilt frontend files.

## Deploy w
... [13382 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; cat .github/workflows/actions.lock .github/workflows/guard-dependencies.yml; ls .github; cat .github/zizmor.yml .github/dependabot.yml .typos.toml _typos.toml 2>/dev/null; grep -n -A5 "zizmor\|typos" pyproject.toml; which lychee markdownlint-cli2; git config user.name; git config user.email
````
<details><summary>result, 10841 chars</summary>

````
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
        - 'actions/download-artifact@v8.0.2'
        - 'actions/setup-python@v7.1.0'
        - 'actions/upload-artifact@v7.0.2'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'dorny/paths-filter@v4.0.3'
        - 'mxschmitt/action-tmate@v3.24'
        - 'oven-sh/setup-bun@v2.2.0'
        - 're-actors/alls-green@v1.3.0'
    '.github/workflows/pre-commit.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'oven-sh/setup-bun@v2.2.0'
        - 'pre-commit-ci/lite-action@v1.2.0'
        - 're-actors/alls-green@v1.3.0'
        - 'tiangolo/pr-push@0.0.4'
    '.github/workflows/prepare-release.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'astral-sh/setup-uv@v10.4.0'
        - 'tiangolo/pr-submit@0.0.1'
    '.github/workflows/test-backend.yml':
        - 'actions/checkout@v7.0.1'
        - 'actions/setup-python@v7.1.0'
        - 'actions/upload-artifact@v7.0.2'
        - 'astral-sh/setup-uv@v10.4.0'
    '.github/workflows/test-docker-compose.yml':
        - 'actions/checkout@v7.0.1'
    '.github/workflows/zizmor.yml':
        - 'actions/checkout@v7.0.1'
        - 'zizmorcore/zizmor-action@v0.9.2'
dependencies:
    'actions/checkout@v7.0.1':
 
... [8341 more characters]
````
</details>

Setting up the spec folder on branch `spec`, then writing the entries for the server. I've read the backend code and its tests.


**15. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec/product docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp -r /work/ursus/template/ci . &&
cat > AGENTS.md <<'EOF'
# Instructions for agents

Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.
EOF
cat > .github/workflows/spec.yml <<'EOF'
name: Spec

on:
  pull_request:

permissions:
  contents: read

jobs:
  spec:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Checkout
        uses: actions/checkout@v7.0.1
        with:
          fetch-depth: 0 # the check looks at every commit of the pull request
          persist-credentials: false
      - uses: taiki-e/install-action@v2
        with:
          tool: lychee@0.25.0
      - run: npm install --global markdownlint-cli2@0.25.0
      - name: Check the spec
        run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"
        env:
          # Only the server is described so far; add the web app here once its spec exists
          CODE: "backend :!*.md"
EOF
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md
git commit -qm "Set up ursus spec check

Spec: none (setup)

cat > docs/spec/product/general.md <<'EOF'
# The server as a whole

## Rules

### The web app and the API share one address

The server delivers the web app and, below `/api/v1`, the API at the same address.

### Lists come in pieces

A list of items or accounts returns at most 100 entries unless the caller asks for another number.
The caller can also say how many entries to skip.

### Lists show the newest first

Entries with a recorded creation time are ordered from newest to oldest.
EOF
cat > docs/spec/product/accounts.md <<'EOF'
# Accounts

## Goals

- As a visitor I want to create my own account, so that I can use the product without waiting for anybody.
- As an admin I want to manage who has an account and what they may do, so that only the right people have access.

## Rules

### Anyone can create an account

No invitation or approval is needed.
The account is active at once, is not an admin, and its email address is not confirmed.

### An address can't be taken twice

Creating an account, or changing an address, is refused if another account has exactly that address.
The refusal says that the address is in use.

### Users manage their own account

A signed-in user can see their account and change its name and email address.
A new address is not confirmed.

### Users can delete their own account

A user who is not an admin can delete their account.

### Deleting an account removes its items

The items are removed for good together with the account.

### Only admins see and manage other accounts

Only an admin can list accounts, view another account, and create, change or delete accounts for others.
An admin decides for each account whether it is active and whether it is an ad
... [5899 more characters]
````
<details><summary>result, 31 chars</summary>

````
(Bash completed with no output)
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec && python3 - <<'EOF'
import re
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b))
f='product/accounts.md'
sub(f,"Creating an account, or changing an address, is refused","Signing up, creating an account as an admin, or changing an address is refused")
sub(f,"Only an admin can list accounts, view another account, and create, change or delete accounts for others.\nAn admin decides for each account whether it is active and whether it is an admin.",
"Only an admin can list accounts, and view, change or delete another account.\nOnly an admin can deactivate an account or make it an admin.")
sub('technical/general.md',"A bcrypt hash is still accepted and replaced at the next sign-in.\nReason: moving to the newer method without making anybody reset a password.",
"A hash of the earlier method is replaced at the next sign-in.\nReason: moving to the newer method without making anybody reset a password.")
EOF
cat > open.md <<'EOF'
# Open questions

## Items: who may read a single item

No entry says it yet.
Changing and deleting are limited to the owner and admins, and a test expects the same for reading, but any signed-in user who has an item's identifier can read it.

- Only owner and admins: the code has to change, and the spec will say "Only the owner or an admin reads, changes or deletes an item".
- Anybody signed in: the spec will say "Any signed-in user can read an item whose identifier they have", and the test has to change.

## Items: the total in a user's own list

The entry "Users list their own items, admins list all" gives a total for admins only.
A user who is not an admin gets their own items, but the total counts everybody's.

- Own items: the code has to change, and the spec will say "A list of items says how many there are in total that the person may list".
- Everybody's on purpose: the spec will say "Every list of items says how many items exist in the whole installation".

## Accounts: short passwords set by an admin

The entry "Passwords have 8 to 128 characters" leaves out an admin changing somebody's password.
There any length up to 128 is accepted, even an empty one.

- Same limits: the code has to change, and the entry will say "This holds wherever a password is set".
- Admins may: the spec will say "An admin who changes a password can set a shorter one".

## Sign-in: recovery when email is not set up

The entry "Password recovery doesn't say who has an account" holds only with email set up.
Without it, a request for a registered address fails with a server error and one for an unknown address succeeds, so anyone can find out who has an account.

- Never tell: the code has to change, and the entry will say "The answer to a recovery request reads the same whether or not an account has that address".
- Acceptable: the spec will say "Without email, password recovery fails for registered addresses".

## Sign-in: using a reset link again

The entry "
... [2690 more characters]
````
<details><summary>result, 228 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
1
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec && python3 - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b))
f='product/sign-in.md'
sub(f,"After that the person signs in again, unless the server is set to another duration.","This is the default; after that the person signs in again.")
sub(f,"### Passwords have 8 to 128 characters\n\nThis holds when","### A chosen password has 8 to 128 characters\n\nThis holds when")
sub(f,"The server can be set to another duration.","This is the default.")
sub(f,"### Admins can preview the reset email\n\nAn admin can get the reset email of any account, including a working link, without it being sent.\n\n","")
sub('product/operation.md',"The sender's name is the project name unless another is configured.","The sender's name is the project name by default.")
sub('product/operation.md',"### Other websites can't use the API from a browser","### Other websites can't read the server's answers")
sub('open.md','"Passwords have 8 to 128 characters" leaves','"A chosen password has 8 to 128 characters" leaves')
sub('open.md',"## Goals and reasons: please confirm","""## Sign-in: admin preview of the reset email

No entry says it yet.
The server has a function for admins that shows the reset email of an account, with a working link, without sending it.
Judging from the code (not run), it always fails, because it labels the subject in a way web servers reject.

- Wanted: the code has to change, and the spec will say "An admin can get the reset email of any account, including a working link, without it being sent".
- Not wanted: the function is removed and the spec stays silent.

## Goals and reasons: please confirm""")
EOF
cd ../..; sh ci/check-spec.sh main; grep -c '^## ' docs/spec/open.md
git add docs/spec && git commit -qm "Add the first spec for the server

Code: none (first spec)
sh ci/check-spec.sh main; git status --short; git log --stat --format='--- %B' main..HEAD; grep -ch '^### ' docs/spec/*/*.md
````
<details><summary>result, 1524 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
11
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 8 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
--- Add the first spec for the server

Code: none (first spec)


 docs/spec/open.md              | 90 ++++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md  | 48 ++++++++++++++++++++++
 docs/spec/product/general.md   | 16 ++++++++
 docs/spec/product/items.md     | 27 +++++++++++++
 docs/spec/product/operation.md | 46 +++++++++++++++++++++
 docs/spec/product/sign-in.md   | 44 +++++++++++++++++++++
 docs/spec/technical/general.md | 45 +++++++++++++++++++++
 7 files changed, 316 insertions(+)
--- Set up ursus spec check

Spec: none (setup)


 .github/workflows/spec.yml | 27 ++++++++++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 147 insertions(+)
9
3
5
9
9
9
````
</details>

The server's first spec is on local branch `spec` (two commits, not pushed): accounts, sign-in and passwords, items, running the server, technical; the web app isn't described.
**Look first:** any signed-in user can read any item whose ID they have, although a test expects a refusal. It's the first of 10 possible faults in `docs/spec/open.md`, which also asks you to confirm the goals and reasons I mostly guessed.
No second agent was available, so I rechecked my own sentences: 8 were wrong or too broad, now narrowed or removed. No project code or tests were run.
Spec check: fails only because of the open questions. Before merging, run `gh actions-lock` for the new `.github/workflows/spec.yml`, which checks only `backend/` against the spec.
Also noticed: sign-up reveals registered addresses; Compose doesn't pass mail port/TLS, sender name or expiry settings; emails don't escape inserted values.
Also: `null` for an email or title, or a negative `skip`, likely causes a server error; list size has no maximum; undated old records sort first.
