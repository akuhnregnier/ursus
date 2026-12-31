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
cd /work/full-stack-fastapi-template; git status; git log --oneline | head -20; ls -a . backend docs /work/ursus/template; ls -R /work/ursus/template | head -40; git ls-files backend; cat AGENTS.md CLAUDE.md 2>/dev/null
````
<details><summary>result (error), 2997 chars</summary>

````
Exit code 1
On branch main
nothing to commit, working tree clean
3d5fc62 Start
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
/work/ursus/template:
ci
docs
skills

/work/ursus/template/ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

/work/ursus/template/docs:
spec

/work/ursus/template/docs/spec:
README.md

/work/ursus/template/skills:
ursus-adopt
ursus-audit
ursus-sync

/work/ursus/template/skills/ursus-adopt:
SKILL.md

/work/ursus/template/skills/ursus-audit:
SKILL.md

/work/ursus/template/skills/ursus-sync:
SKILL.md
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
backend/scripts/tests-st
... [497 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template; T=/work/ursus/template; cat $T/docs/spec/README.md $T/ci/*; ls -R .agents .claude .github | head -60; git ls-files | grep -iE 'agents|claude|skill'
````
<details><summary>result, 11879 chars</summary>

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
... [9379 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat main.py api/main.py api/deps.py api/routes/*.py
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
cd /work/full-stack-fastapi-template/backend/app; cat core/*.py crud.py models.py utils.py initial_data.py
````
<details><summary>result, 15293 chars</summary>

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
... [12793 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml backend/Dockerfile backend/scripts/*.sh backend/pyproject.toml
````
<details><summary>result, 12658 chars</summary>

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
... [10158 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md backend/README.md development.md deployment.md
````
<details><summary>result, 17629 chars</summary>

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
... [15129 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/*.py; cat app/alembic/env.py app/alembic/versions/*.py
````
<details><summary>result, 2179 chars</summary>

````
<persisted-output>
Output too large (48.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/1f45eccf-4b4a-4ff0-84cc-8929742f5bdf/tool-results/b1xwn0eck.txt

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
[… 46.7KB omitted …]
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("owner_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["owner_id"],
            ["user.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_table("item")
    op.drop_index(op.f("ix_user_email"), table_name="user")
    op.drop_table("user")
    # ### end Alembic commands ###
"""Add created_at to User and Item

Revision ID: fe56fa70289e
Revises: 1a31ce608336
Create Date: 2026-01-23 15:50:37.171462

"""
from alembic import op
import sqlalchemy as sa
import sqlmodel.sql.sqltypes


# revision identifiers, used by Alembic.
revision = 'fe56fa70289e'
down_revision = '1a31ce608336'
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.add_column('item', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
    op.add_column('user', sa.Column('created_at', sa.DateTime(timezone=True), nullable=True))
    # ### end Alembic commands ###


def downgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.drop_column('user', 'created_at')
    op.drop_column('item', 'created_at')
    # ### end Alembic commands ###
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/1f45eccf-4b4a-4ff0-84cc-8929742f5bdf/tool-results/b1xwn0eck.txt"
}
````
<details><summary>result, 56302 chars</summary>

````
1	from collections.abc import Generator
2	
3	import pytest
4	from fastapi.testclient import TestClient
5	from sqlmodel import Session, delete
6	
7	from app.core.config import settings
8	from app.core.db import engine, init_db
9	from app.main import app
10	from app.models import Item, User
11	from tests.utils.user import authentication_token_from_email
12	from tests.utils.utils import get_superuser_token_headers
13	
14	
15	@pytest.fixture(scope="session", autouse=True)
16	def db() -> Generator[Session]:
17	    with Session(engine) as session:
18	        init_db(session)
19	        yield session
20	        statement = delete(Item)
21	        session.execute(statement)
22	        statement = delete(User)
23	        session.execute(statement)
24	        session.commit()
25	
26	
27	@pytest.fixture(scope="module")
28	def client() -> Generator[TestClient]:
29	    with TestClient(app) as c:
30	        yield c
31	
32	
33	@pytest.fixture(scope="module")
34	def superuser_token_headers(client: TestClient) -> dict[str, str]:
35	    return get_superuser_token_headers(client)
36	
37	
38	@pytest.fixture(scope="module")
39	def normal_user_token_headers(client: TestClient, db: Session) -> dict[str, str]:
40	    return authentication_token_from_email(
41	        client=client, email=settings.EMAIL_TEST_USER, db=db
42	    )
43	import uuid
44	
45	from fastapi.testclient import TestClient
46	from sqlmodel import Session
47	
48	from app.core.config import settings
49	from tests.utils.item import create_random_item
50	
51	
52	def test_create_item(
53	    client: TestClient, superuser_token_headers: dict[str, str]
54	) -> None:
55	    data = {"title": "Foo", "description": "Fighters"}
56	    response = client.post(
57	        f"{settings.API_V1_STR}/items/",
58	        headers=superuser_token_headers,
59	        json=data,
60	    )
61	    assert response.status_code == 200
62	    content = response.json()
63	    assert content["title"] == data["title"]
64	    assert content["description"] == data["description"]
65	    assert "id" in content
66	    assert "owner_id" in content
67	
68	
69	def test_read_item(
70	    client: TestClient, superuser_token_headers: dict[str, str], db: Session
71	) -> None:
72	    item = create_random_item(db)
73	    response = client.get(
74	        f"{settings.API_V1_STR}/items/{item.id}",
75	        headers=superuser_token_headers,
76	    )
77	    assert response.status_code == 200
78	    content = response.json()
79	    assert content["title"] == item.
... [53802 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat deployment-docker-compose.md; cat .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml .github/workflows/test-backend.yml; cat packages/react-email/emails/*.tsx; cat backend/app/email-templates/new_account.html | sed 's/<[^>]*>/ /g' | tr -s ' \n'; cat .pre-commit-config.yaml .gitignore; ls frontend; grep -rn "private\|health-check\|test-email\|signup\|skip\|limit" frontend/src --include=*.tsx | head -30
````
<details><summary>result, 19670 chars</summary>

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
... [17170 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat .fastapicloudignore .dockerignore backend/.dockerignore; git ls-files .env frontend/.env; which lychee markdownlint-cli2
````
<details><summary>result, 343 chars</summary>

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
.env
frontend/.env
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
````
</details>

Still writing the spec: I've read the backend and am now turning it into spec files and open questions on the `spec` branch.


**12. Bash** 
````
git checkout -qb spec && T=/work/ursus/template
mkdir -p docs/spec ci && cp $T/docs/spec/README.md docs/spec/ && cp $T/ci/check-spec.sh $T/ci/github-workflow.yml $T/ci/spec.markdownlint.json ci/
cat > .github/workflows/spec.yml <<'EOF'
# From ci/github-workflow.yml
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
          # The spec covers the server so far, not the web app
          CODE: "backend compose.yml compose.deploy.yml .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml packages/react-email :!*.md"
EOF
echo 'Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.' > AGENTS.md
echo '@AGENTS.md' > CLAUDE.md
git add ci docs/spec/README.md .github/workflows/spec.yml AGENTS.md CLAUDE.md
git commit -qm "Set up the spec and its check

Spec: none (setup)

mkdir -p docs/spec/product/accounts docs/spec/product/items docs/spec/product/operation docs/spec/technical
cat > docs/spec/product/general.md <<'EOF'
# The server as a whole

## Rules

### Other programs can use everything through one interface

The interface is found under `/api/v1`.
Its description and the pages that document it can be read without signing in, also in production.

### A web page from another address can't use the interface

A browser lets pages call it only if they come from the server's own address or from the one address that the operator names for the web app.

### Lists come in pages, the newest first

A list of accounts or items gives 100 entries unless the caller asks for another number, and the caller can skip entries to get the following ones.
The product sets no highest number.
Entries are ordered by the time they were made, the newest first.
Entries without a recorded time come before them.
EOF
cat > docs/spec/product/accounts/general.md <<'EOF'
# Accounts

## Goals

- As a person I want an account of my own, so that what I store is kept for me.
- As an administrator I want to manage who has an account and what they may do, so that only the right people use the product.

## Rules

### An account has an email address, a password and, if wanted, a name

The address is how the person signs in.
No two accounts have the same address, written the same way.
Address and name have at most 255 characters each.

### There are two kinds of account

An account is an ordinary one or an administrator's, and it is active or deactivated.

### Passwords are never store
... [12315 more characters]
````
<details><summary>result (error), 242 chars</summary>

````
Exit code 1
🔍 16 Total (in 1ms) 🔗 9 Unique ✅ 16 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**13. Bash** 
````
python3 -I - <<'EOF'
def sub(f, a, b):
    p = "docs/spec/" + f
    s = open(p).read()
    assert s.count(a) == 1, (f, a)
    open(p, "w").write(s.replace(a, b))
sub("product/general.md", "gives 100 entries unless", "gives up to 100 entries unless")
g = "product/accounts/general.md"
s = open("docs/spec/" + g).read()
s = s[:s.index("### Passwords are never")] + """### Passwords are not stored readably

The server keeps only a scrambled form from which the password can't be read back.
Account details read through the interface never include a password.
"""
open("docs/spec/" + g, "w").write(s)
sub("product/accounts/signing-in.md", "While email is set up, the answer", "While email is set up and working, the answer")
sub("product/accounts/signing-in.md", "\n### Administrators can get the reset email of any account as a page\n\nIt is meant for looking at what would be sent.\n", "")
sub("product/operation/emails.md", "It shows whether sending is set up correctly.", "Its arrival shows that sending works.")
sub("product/operation/setup.md", "### A health check", """### On one's own server a database administration page comes with it

It is reached at the address `adminer` in front of the product's domain, and it asks for the database's own sign-in.

### A health check""")
sub("open.md", "then even an empty one is taken.\n", "then even an empty one is taken.\nThe owner of a password shorter than 8 characters can't change it while signed in.\n")
sub("open.md", 'About "Administrators can get the reset email of any account as a page" in [signing in](product/accounts/signing-in.md).\n', "About the page on which an administrator can see the reset email of any account, which no entry states yet.\n")
sub("open.md", "- Keep: the entry stays, and the code is repaired.\n- Remove: the entry goes, and so does the code.", '- Keep: add "Administrators can see the reset email of any account as a page" to [signing in](product/accounts/signing-in.md), and the code is repaired.\n- Remove: no sentence is added, and the code goes.')
EOF
sh ci/check-spec.sh main; git add docs/spec && git commit -qm "Write the first spec for the server

Code: none (first spec)
````
<details><summary>result, 1659 chars</summary>

````
🔍 15 Total (in 1ms) 🔗 8 Unique ✅ 15 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 15 Total (in 1ms) 🔗 8 Unique ✅ 15 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
94571c2 Write the first spec for the server
 docs/spec/open.md                            | 89 ++++++++++++++++++++++++++++
 docs/spec/product/accounts/administration.md | 18 ++++++
 docs/spec/product/accounts/general.md        | 23 +++++++
 docs/spec/product/accounts/own-account.md    | 28 +++++++++
 docs/spec/product/accounts/signing-in.md     | 24 ++++++++
 docs/spec/product/general.md                 | 19 ++++++
 docs/spec/product/items/items.md             | 25 ++++++++
 docs/spec/product/operation/emails.md        | 17 ++++++
 docs/spec/product/operation/setup.md         | 33 +++++++++++
 docs/spec/technical/general.md               | 35 +++++++++++
 docs/spec/technical/security.md              | 15 +++++
 11 files changed, 326 insertions(+)
717ac5f Set up the spec and its check
 .github/workflows/spec.yml | 22 ++++++++++++++++++++
 AGENTS.md                  |  1 +
 CLAUDE.md                  |  1 +
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 7 files changed, 141 insertions(+)
````
</details>

On branch `spec` (two commits, not pushed): the server's accounts, sign-in, items, emails, setup, constraints and decisions; the web app isn't described, and the spec CI check ignores it.
**Look first** at `docs/spec/open.md`: any signed-in user can read any item by its identifier, and the FastAPI Cloud workflow can create the first administrator with password `changethis`.
It has 10 questions, one of which covers my guessed goals and reasons; the spec check passes links and formatting and stays red only because of that file.
I checked over twenty sentences against the code: 4 were wrong and are fixed, and I moved the reset-email preview, which likely fails on a real server, into a question.
I read the code without running it or its tests, so behaviour that depends on libraries (such as mail delivery failures) is the least certain.
Other likely faults: sending `null` for email, active status or title, or a negative page size, probably gives a server error; Compose doesn't pass on the mail port or TLS settings.
Also: a manual Compose deploy can pick up the development mail settings from `.env`, and nothing limits repeated sign-in attempts.
Setup also added `AGENTS.md`, `CLAUDE.md`, `ci/` and `.github/workflows/spec.yml`.
