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
git status && git log --oneline | head -5 && git branch -a && ls -A . backend && find /work/ursus/template -type f | head -50
````
<details><summary>result, 885 chars</summary>

````
On branch main
nothing to commit, working tree clean
8994af8 Start
* main
.:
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

backend:
.dockerignore
.gitignore
Dockerfile
README.md
alembic.ini
app
pyproject.toml
scripts
tests
/work/ursus/template/skills/ursus-adopt/SKILL.md
/work/ursus/template/skills/ursus-audit/SKILL.md
/work/ursus/template/skills/ursus-sync/SKILL.md
/work/ursus/template/docs/spec/README.md
/work/ursus/template/ci/spec.markdownlint.json
/work/ursus/template/ci/check-spec.sh
/work/ursus/template/ci/github-workflow.yml
````
</details>

**3. Bash** 
````
cd /work/ursus/template && cat docs/spec/README.md ci/*; 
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
git ls-files backend .github scripts hooks .env compose* '*.md' .agents .claude .pre-commit-config.yaml | grep -v '^img' 
````
<details><summary>result, 3314 chars</summary>

````
.agents/skills/fastapi
.agents/skills/library-skills/.library-skills.json
.agents/skills/library-skills/SKILL.md
.agents/skills/sqlmodel
.claude/skills/fastapi
.claude/skills/library-skills/.library-skills.json
.claude/skills/library-skills/SKILL.md
.claude/skills/sqlmodel
.claude/skills/ursus-adopt/SKILL.md
.claude/skills/ursus-audit/SKILL.md
.claude/skills/ursus-sync/SKILL.md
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
.pre-commit-config.yaml
CONTRIBUTING.md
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
backen
... [814 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/main.py app/models.py app/crud.py app/api/deps.py app/api/main.py app/api/routes/*.py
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
    id: uuid.UU
... [22268 more characters]
````
</details>

**6. Bash** 
````
cat app/core/*.py app/utils.py app/initial_data.py scripts/*.sh Dockerfile pyproject.toml alembic.ini app/alembic/env.py app/alembic/versions/*.py
````
<details><summary>result, 27159 chars</summary>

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
... [24659 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template && cat .env compose*.yml; cat backend/README.md development.md deployment.md
````
<details><summary>result, 22982 chars</summary>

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
    restart: always
    ports:
      # Listen on port 80, default for HTTP, necessary to redirect to HTTPS
      - "80:80"
      # Listen on port 443, default for HTTPS
      - "443:443"
    volumes:
      # Mount the volume to store the certificates
      - traefik-certificates:/certificates
    command:
      # Enable Docker in Traefik, so that it reads labels from Docker services
      - --providers.docker
      # Do not expose all Docker services, only the ones explicitly exposed
      - --providers.docker.exposedbydefault=false
      # Create an entrypoint "http" listening on port 80
      - --entrypoints.http.address=:80
      # Redirect all HTTP traffic to HTTPS
      - --entrypoints.http.http.redirections.entrypoint.to=https
      - --entrypoints.http.http.redirections.entrypoint.scheme=https
      # Create an entrypoint "https" listening on port 443
      - --entrypoints.https.address=:443
      # Store the Let's Encrypt certificates in the mounted volume
      - --certificatesresolvers.le.acme.storage=/certificates/acme.json
      # Use the TLS Challenge for Let's Encrypt
      - --certificatesresolvers.le.acme.tlschallenge=true
      # Enable the access log, with HTTP requests
      - --accesslog
      # Enable the Traefik log, for configurations and errors
      - --log

  db:
    restart: always

  adminer:
    restart: always
    labels:
      # Route HTTPS traffic for the Adminer subdomain
      - traefik.http.routers.adminer-https.rule=Host(`adminer.${DOMAIN:?Variable not set}`)
      - traefik.http.routers.adminer-https.entrypoints=https
      - traefik.http.routers.adminer-https.tls=true
      # Use the Let's Encrypt resolver
      - traefik.http.routers.adminer-https.tls.certresolver=le

  backend:
    restart: always
    environment:
      FRONTEND_HOST: https://${DOMAIN:?Variable not set}
    labels:
      # Route HTTPS traffic for this domain
      - traefik.http.routers.backend-https.rule=Host(`${DOMAIN:?Variable not set}`)
      - traefik.http.routers.backend-https.entrypoints=h
... [20482 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/*.py
````
<details><summary>result, 2195 chars</summary>

````
<persisted-output>
Output too large (36.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a2a07182-256d-44bd-b36f-7cdb20f79db1/tool-results/bd3hg8c2e.txt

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
cd /work/full-stack-fastapi-template && cat README.md deployment-docker-compose.md .pre-commit-config.yaml; cat app/email-templates 2>/dev/null; cat backend/app/email-templates/*.html | sed 's/<[^>]*>/\n/g' | grep -E '[a-zA-Z{]' | grep -v '[;{] *$' | head -80; cat .github/workflows/test-backend.yml .github/workflows/pre-commit.yml .github/workflows/deploy.yml
````
<details><summary>result, 19797 chars</summary>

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
... [17297 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/a2a07182-256d-44bd-b36f-7cdb20f79db1/tool-results/bd3hg8c2e.txt"
}
````
<details><summary>result, 42447 chars</summary>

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
... [39947 more characters]
````
</details>

**11. Bash** 
````
cat release-notes.md | head -80; grep -niE "secur|timing|enumerat|password|email|item|user|uuid|cloud|postgres" release-notes.md | head -90; cat CONTRIBUTING.md | head -30; cat .github/workflows/deploy-docker-compose.yml .github/workflows/test-docker-compose.yml; cat frontend/src/routes/reset-password.tsx | head -60
````
<details><summary>result, 2063 chars</summary>

````
<persisted-output>
Output too large (30.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a2a07182-256d-44bd-b36f-7cdb20f79db1/tool-results/b615m656c.txt

Preview (first 2KB):
# Release Notes

## Latest Changes

### Fixes

* 🐛 Fix intermittent 502 errors when Traefik reuses idle backend connections. PR [#2558](https://github.com/fastapi/full-stack-fastapi-template/pull/2558) by [@tiangolo](https://github.com/tiangolo).
* 🐛 Fix Sonner toast theme sync. PR [#2450](https://github.com/fastapi/full-stack-fastapi-template/pull/2450) by [@chris-bs23](https://github.com/chris-bs23).
* 🐛 Add background to the sticky layout header. PR [#2384](https://github.com/fastapi/full-stack-fastapi-template/pull/2384) by [@istoutjesdijk](https://github.com/istoutjesdijk).

### Refactors

* ♻️ Simplify database readiness checks. PR [#2460](https://github.com/fastapi/full-stack-fastapi-template/pull/2460) by [@tiangolo](https://github.com/tiangolo).
* ✅ Simplify password reset E2E tests. PR [#2453](https://github.com/fastapi/full-stack-fastapi-template/pull/2453) by [@alejsdev](https://github.com/alejsdev).
* 💄 Refactor email templates and components for improved styling. PR [#2451](https://github.com/fastapi/full-stack-fastapi-template/pull/2451) by [@alejsdev](https://github.com/alejsdev).
* ♻️ Replace Mailcatcher with Mailpit for local email testing. PR [#2436](https://github.com/fastapi/full-stack-fastapi-template/pull/2436) by [@alejsdev](https://github.com/alejsdev).

### Docs

* 🎨 Enable Ruff formatting for Python in Markdown. PR [#2517](https://github.com/fastapi/full-stack-fastapi-template/pull/2517) by [@tiangolo](https://github.com/tiangolo).
* 📝 Update README.md with Mailpit and React Email. PR [#2452](https://github.com/fastapi/full-stack-fastapi-template/pull/2452) by [@alejsdev](https://github.com/alejsdev).
* 📝 Simplify project documentation. PR [#2442](https://github.com/fastapi/full-stack-fastapi-template/pull/2442) by [@tiangolo](https://github.com/tiangolo).

### Internal

...
</persisted-output>
````
</details>

**12. Bash** 
````
which lychee markdownlint-cli2; python3 --version; git config user.name; git config user.email; find / -name '*.py' -path '*site-packages/fastapi/applications.py' 2>/dev/null | head
````
<details><summary>result, 477 chars</summary>

````
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
Python 3.13.18
Dev
dev@localhost
/root/.cache/uv/archive-v0/WGFz2-38Fl5vazIt/lib/python3.14/site-packages/fastapi/applications.py
/root/.cache/uv/archive-v0/YXJKOvFGXk4clQ6B/lib/python3.13/site-packages/fastapi/applications.py
/root/.cache/uv/archive-v0/3Rt5PnDlLkEdPvlw/lib/python3.13/site-packages/fastapi/applications.py
/root/.cache/uv/archive-v0/thPiF3Zdc3tNsuVW/lib/python3.14/site-packages/fastapi/applications.py
````
</details>

**13. Bash** 
````
grep -niE "secur|timing|enumerat|password|superuser|signup|sign.?up|uuid|cloud|postgres|argon|bcrypt|cascade|sentry|CORS|frontend.*(serve|built)|serve|recover|private" release-notes.md | head -80
````
<details><summary>result, 11899 chars</summary>

````
14:* ✅ Simplify password reset E2E tests. PR [#2453](https://github.com/fastapi/full-stack-fastapi-template/pull/2453) by [@alejsdev](https://github.com/alejsdev).
46:* ⬆ Update sentry-sdk[fastapi] requirement from <3.0.0,>=2.68.1 to >=2.70.0,<3.0.0. PR [#2498](https://github.com/fastapi/full-stack-fastapi-template/pull/2498) by [@dependabot[bot]](https://github.com/apps/dependabot).
55:* ⬆ Update pwdlib[argon2,bcrypt] requirement from >=0.3.0 to >=0.3.1. PR [#2468](https://github.com/fastapi/full-stack-fastapi-template/pull/2468) by [@dependabot[bot]](https://github.com/apps/dependabot).
56:* ⬆ Update sentry-sdk[fastapi] requirement from <3.0.0,>=2.66.1 to >=2.68.1,<3.0.0. PR [#2467](https://github.com/fastapi/full-stack-fastapi-template/pull/2467) by [@dependabot[bot]](https://github.com/apps/dependabot).
66:* ☁️ Add FastAPI Cloud deployment. PR [#2438](https://github.com/fastapi/full-stack-fastapi-template/pull/2438) by [@tiangolo](https://github.com/tiangolo).
97:* ✅ Fix sign-up test race. PR [#2422](https://github.com/fastapi/full-stack-fastapi-template/pull/2422) by [@tiangolo](https://github.com/tiangolo).
102:* ♻️ Simplify CORS configuration. PR [#2429](https://github.com/fastapi/full-stack-fastapi-template/pull/2429) by [@tiangolo](https://github.com/tiangolo).
115:* ♻️ Serve frontend from FastAPI. PR [#2393](https://github.com/fastapi/full-stack-fastapi-template/pull/2393) by [@tiangolo](https://github.com/tiangolo).
116:* 🔧 Refactor PostgreSQL env var config. PR [#2392](https://github.com/fastapi/full-stack-fastapi-template/pull/2392) by [@tiangolo](https://github.com/tiangolo).
125:* ⬆️ Upgrade Sentry and FastAPI. PR [#2181](https://github.com/fastapi/full-stack-fastapi-template/pull/2181) by [@patrick91](https://github.com/patrick91).
133:* 📝 Update security policy. PR [#2297](https://github.com/fastapi/full-stack-fastapi-template/pull/2297) by [@tiangolo](https://github.com/tiangolo).
148:* ⬆ Update sentry-sdk[fastapi] requirement from <3.0.0,>=2.63.0 to >=2.66.1,<3.0.0. PR [#2400](https://github.com/fastapi/full-stack-fastapi-template/pull/2400) by [@dependabot[bot]](https://github.com/apps/dependabot).
150:* 👷 Improve workflows for private repos. PR [#2394](https://github.com/fastapi/full-stack-fastapi-template/pull/2394) by [@tiangolo](https://github.com/tiangolo).
155:* ⬆ Update sentry-sdk[fastapi] requirement from <3.0.0,>=2.0.0 to >=2.63.0,<3.0.0. PR [#2373](https://github.com/fastapi/full-stack-fastapi-template/pull/2373) by [@dependab
... [9399 more characters]
````
</details>

**14. Bash** 
````
d=/root/.cache/uv/archive-v0; for f in $d/*/lib/python3.14/site-packages/fastapi/applications.py; do s=${f%/fastapi/applications.py}; ls $s | grep -iE "^(fastapi|pwdlib|pydantic|sqlmodel|emails|pyjwt)-" ; echo "== $s"; done; grep -n '"fastapi"' -A3 /work/full-stack-fastapi-template/uv.lock | head; grep -A1 -E '^name = "(fastapi|sqlmodel|emails|pydantic)"$' /work/full-stack-fastapi-template/uv.lock
````
<details><summary>result, 662 chars</summary>

````
fastapi-0.168.4.dist-info
pydantic-2.14.4.dist-info
== /root/.cache/uv/archive-v0/WGFz2-38Fl5vazIt/lib/python3.14/site-packages
fastapi-0.168.4.dist-info
pydantic-2.14.4.dist-info
== /root/.cache/uv/archive-v0/thPiF3Zdc3tNsuVW/lib/python3.14/site-packages
73:    { name = "fastapi", extra = ["standard"] },
74-    { name = "httpx" },
75-    { name = "jinja2" },
76-    { name = "psycopg", extra = ["binary"] },
--
82:    { name = "sentry-sdk", extra = ["fastapi"] },
83-    { name = "sqlmodel" },
84-]
85-
--
name = "emails"
version = "1.1.3"
--
name = "fastapi"
version = "0.165.0"
--
name = "pydantic"
version = "2.14.4"
--
name = "sqlmodel"
version = "0.0.50"
````
</details>

I've read the backend and its tests. Now I'm checking some library behaviour the spec sentences depend on, then I'll write the spec.


**15. Bash** 
````
cd /root/.cache/uv/archive-v0; S=WGFz2-38Fl5vazIt/lib/python3.14/site-packages; ls $S; grep -n "def frontend" -A90 $S/fastapi/routing.py | head -150; find . -maxdepth 5 -type d \( -name sqlmodel -o -name emails -o -name pwdlib -o -name jwt \) | head
````
<details><summary>result, 4951 chars</summary>

````
_pytest
_virtualenv.pth
_virtualenv.py
annotated_doc
annotated_doc-0.0.7.dist-info
annotated_types
annotated_types-0.8.0.dist-info
anyio
anyio-4.16.0.dist-info
ast_serialize
ast_serialize-0.13.1.dist-info
c3c6d6eb3d8a84a684cb__mypyc.cpython-314-x86_64-linux-gnu.so
certifi
certifi-2026.11.20.dist-info
fastapi
fastapi-0.168.4.dist-info
h11
h11-0.16.0.dist-info
httpcore
httpcore-1.0.9.dist-info
httpx
httpx-0.29.0.dist-info
idna
idna-3.22.dist-info
iniconfig
iniconfig-2.3.1.dist-info
librt
librt-0.17.0.dist-info
mypy
mypy-2.5.0.dist-info
mypy_extensions-1.2.0.dist-info
mypy_extensions.py
mypyc
opentelemetry
opentelemetry_api-1.46.2.dist-info
packaging
packaging-26.4.dist-info
pathspec
pathspec-1.1.1.dist-info
pluggy
pluggy-1.7.0.dist-info
py.py
pydantic
pydantic-2.14.4.dist-info
pydantic_core
pydantic_core-2.50.5.dist-info
pygments
pygments-2.21.1.dist-info
pytest
pytest-9.2.0.dist-info
starlette
starlette-1.11.2.dist-info
typing_extensions-4.16.0.dist-info
typing_extensions.py
typing_inspection
typing_inspection-0.4.5.dist-info
2859:    def frontend(
2860-        self,
2861-        path: Annotated[
2862-            str,
2863-            Doc(
2864-                """
2865-                The URL path prefix where the frontend build should be served.
2866-                """
2867-            ),
2868-        ],
2869-        *,
2870-        directory: Annotated[
2871-            str | os.PathLike[str],
2872-            Doc(
2873-                """
2874-                The directory containing the static frontend build output.
2875-                """
2876-            ),
2877-        ],
2878-        fallback: Annotated[
2879-            Literal["auto", "index.html", "404.html"] | None,
2880-            Doc(
2881-                """
2882-                The fallback file behavior for missing frontend paths.
2883-                """
2884-            ),
2885-        ] = "auto",
2886-        check_dir: Annotated[
2887-            bool | Literal["auto"],
2888-            Doc(
2889-                """
2890-                Check that the frontend directory exists when the app is created. When
2891-                set to `"auto"`, skip the check with a warning when `FASTAPI_ENV` is
2892-                `"development"`, and check it otherwise. The `fastapi dev` command
2893-                sets `FASTAPI_ENV` to `"development"` if it is not already set.
2894-                """
2895-            ),
2896-        ] = "auto",
2897-    ) -> None:
2898-        """
2899-        S
... [2451 more characters]
````
</details>

**16. Bash** 
````
cd /root/.cache/uv/archive-v0/BcKNqUPRXTNQQDWz/lib/python3.14/site-packages; ls | grep -i info; grep -n "fail_silently" -B2 -A12 emails/backend/smtp/backend.py | head -90; cd /work/full-stack-fastapi-template; cat .fastapicloudignore .dockerignore backend/.dockerignore; grep -n "prestart\|FASTAPI_ENV" -r .github/workflows compose*.yml frontend/tests 2>/dev/null | head -20
````
<details><summary>result, 4453 chars</summary>

````
annotated_types-0.9.0.dist-info
argon2_cffi-25.1.0.dist-info
argon2_cffi_bindings-26.2.0.dist-info
bcrypt-5.0.0.dist-info
cffi-2.1.1.dist-info
dkimpy-1.1.8.dist-info
dnspython-2.9.2.dist-info
email_validator-2.4.0.dist-info
emails-1.1.3.dist-info
idna-3.22.dist-info
puremagic-2.3.1.dist-info
pwdlib-0.4.2.dist-info
pycparser-3.12.dist-info
pydantic-2.14.4.dist-info
pydantic_core-2.50.5.dist-info
python_dateutil-4.0.0.dist-info
typing_extensions-4.16.0.dist-info
typing_inspection-0.4.5.dist-info
tzdata-2026.6.dist-info
31-    response_cls = SMTPResponse
32-
33:    def __init__(self, ssl: bool = False, fail_silently: bool = True,
34-                 mail_options: list[str] | None = None, **kwargs: Any) -> None:
35-
36-        self.smtp_cls = self.connection_ssl_cls if ssl else self.connection_cls
37-
38-        self.ssl = ssl
39-        self.tls = kwargs.get('tls')
40-        if self.ssl and self.tls:
41-            raise ValueError(
42-                "ssl/tls are mutually exclusive, so only set "
43-                "one of those settings to True.")
44-
45-        kwargs.setdefault('timeout', self.DEFAULT_SOCKET_TIMEOUT)
--
51-        self.host: str | None = kwargs.get('host')
52-        self.port: int = kwargs['port']  # always set as int two lines above
53:        self.fail_silently = fail_silently
54-        self.mail_options = mail_options or []
55-
56-        self._client: SMTPClientWithResponse | None = None
57-
58-    def get_client(self) -> SMTPClientWithResponse:
59-        if self._client is None:
60-            self._client = self.smtp_cls(parent=self, **self.smtp_cls_kwargs)
61-        return self._client
62-
63-    def close(self) -> None:
64-
65-        """
--
71-                self._client.quit()
72-            except Exception:
73:                    if self.fail_silently:
74-                        return
75-                    raise
76-            finally:
77-                self._client = None
78-
79-    def make_response(self, exception: Exception | None = None) -> SMTPResponse:
80-        return self.response_cls(backend=self, exception=exception)
81-
82-    def retry_on_disconnect(self, func: Callable[..., SMTPResponse | None]) -> Callable[..., SMTPResponse | None]:
83-        @wraps(func)
84-        def wrapper(*args: Any, **kwargs: Any) -> SMTPResponse | None:
85-            try:
--
99-        except smtplib.SMTPException as exc:
100-            response = self.make_response(exception=exc)
101:            if not self.fail_silently:
1
... [1953 more characters]
````
</details>

**17. MarkChapter** 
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

**18. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/check-spec.sh /work/ursus/template/ci/spec.markdownlint.json ci/ && ls -l ci && head -30 .github/workflows/actions.lock && grep -c . .github/workflows/actions.lock && grep -n "actions.lock\|lock" .github/workflows/zizmor.yml .github/dependabot.yml
````
<details><summary>result, 1352 chars</summary>

````
total 12
-rw-r--r-- 1 root root 4478 Dec 30 17:39 check-spec.sh
-rw-r--r-- 1 root root   65 Dec 30 17:39 spec.markdownlint.json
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
154
````
</details>

**19. Bash** 
````
cat > .github/workflows/spec.yml <<'EOF'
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
          # The spec covers the server so far; widen this when the web app is described
          CODE: "backend compose.yml compose.deploy.yml :!*.md"
EOF
line='Before you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.'
printf '# Instructions for agents\n\n%s\nThe spec covers the server (`backend/`) so far, not the web app.\n' "$line" > AGENTS.md
printf '@AGENTS.md\n' > CLAUDE.md

mkdir -p docs/spec/product/{accounts,administration,items,operation} docs/spec/technical
cd docs/spec
cat > product/general.md <<'EOF'
# The product

## Goals

As somebody who starts a new product I want accounts, administration and a first kind of record to be there already, so that I can build what is special about my product.

## Rules

### Programs reach the server under /api/v1

The web app and other programs use the same interface.
Signing in there follows the usual OAuth2 form with a user name, which is the email address, and a password.

### A deactivated account can do nothing that needs a sign-in

It can't sign in, and sign-ins it already has stop working at once.
It can't set a new password through a recovery link.

### A password has 8 to 128 characters

This holds when somebody signs up, when an administrator creates an account, when users change their own password and when a password is set through a recovery link.

### Names, addresses and titles have at most 255 characters

This holds for email addresses, people's names, item titles and item descriptions.

### No two accounts have exactly the same email address

Creating an account or changing an address is refused when another account already has that address.

### Lists show newer entries first, 100 at a time

This holds for the list of items and the list of accounts.
Among entries whose time of creation is known, newer ones come before older ones.
Whoever asks can skip entries and ask for another number of them.
EOF
cat > product/accounts/signing-in.md <<'EOF'
# Signing up and signing in

## Goals

As a visitor I want to get my own account and get back into it, so that what I keep there is there for me.

## Rules

### Anybody can create an account

It takes an email address and a password, and optionally a name.
The account is active at once, without confirming the address, and is not an administrator.

### A sign-in lasts 8 days

After that the user signs in again.
Whoever runs th
... [11741 more characters]
````
<details><summary>result (error), 239 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 14 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

**20. Bash** 
````
cat > /tmp/fix.py <<'EOF'
def sub(f, old, new):
    p = "docs/spec/" + f
    s = open(p).read()
    assert s.count(old) == 1, (f, old)
    open(p, "w").write(s.replace(old, new))
sub("product/accounts/signing-in.md", "After that the user signs in again.\nWhoever runs the product can set another duration.", "After that the user signs in again.")
sub("product/accounts/password-recovery.md", "### A recovery link is sent by email on request\n\nAnybody", "### Where email is set up, a recovery link is sent on request\n\nAnybody")
sub("product/accounts/password-recovery.md", "### A recovery link works for 48 hours", "### A recovery link expires after 48 hours")
sub("product/accounts/password-recovery.md", "The email says how long the link works.\nWhoever runs the product can set another duration.", "The email says how long the link works.")
sub("product/operation/email.md", "The subject starts with it, and it is the sender's name unless another one is configured.", "The subject starts with it.")
sub("product/general.md", "### A password has 8 to 128 characters\n\nThis holds when somebody signs up, when an administrator creates an account, when users change their own password and when a password is set through a recovery link.", "### A newly chosen password has 8 to 128 characters\n\nThis holds when somebody signs up, when an administrator creates an account, when users change their own password and when a password is set through a recovery link.")
sub("technical/accounts.md", "Every request looks up the account again", "Every request that needs a sign-in looks up the account again")
sub("product/administration/users.md", "### A new user gets the password by email", "### A new user is sent the password by email")
sub("product/administration/users.md", "It goes to any address they give, to try out the email setup.", "Where email is set up, it goes to any address they give, to try out the setup.")
EOF
python3 -I /tmp/fix.py && sh ci/check-spec.sh main; git add AGENTS.md CLAUDE.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -q -m "Set up ursus: spec instructions and CI check

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result, 1773 chars</summary>

````
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 14 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 14 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
0941898 Add the first spec for the server
 docs/spec/open.md                               | 82 +++++++++++++++++++++++++
 docs/spec/product/accounts/own-account.md       | 21 +++++++
 docs/spec/product/accounts/password-recovery.md | 21 +++++++
 docs/spec/product/accounts/signing-in.md        | 21 +++++++
 docs/spec/product/administration/users.md       | 43 +++++++++++++
 docs/spec/product/general.md                    | 35 +++++++++++
 docs/spec/product/items/items.md                | 25 ++++++++
 docs/spec/product/operation/email.md            | 20 ++++++
 docs/spec/product/operation/setup.md            | 45 ++++++++++++++
 docs/spec/technical/accounts.md                 | 13 ++++
 docs/spec/technical/data.md                     | 12 ++++
 docs/spec/technical/email.md                    |  8 +++
 docs/spec/technical/general.md                  | 19 ++++++
 13 files changed, 365 insertions(+)
c516282 Set up ursus: spec instructions and CI check
 .github/workflows/spec.yml | 21 +++++++++++++++++++
 AGENTS.md                  |  4 ++++
 CLAUDE.md                  |  1 +
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 128 insertions(+)
````
</details>

The first spec for `backend/` is on branch `spec` (setup and spec in separate commits). It covers accounts, account administration, items, setup and email; the web app and email wording aren't described.
**Look first:** any signed-in user can read any item by its ID, although a test expects a refusal; and a FastAPI Cloud deploy with a missing secret can create the admin with password `changethis`.
`docs/spec/open.md` has these among 10 fault questions, plus one asking you to confirm the goals, constraints and reasons I guessed; the spec check stays red until you answer.
In my recheck of over twenty sentences, 6 were wrong and are fixed. I only read code (no app or tests run); of the checks, only `ci/check-spec.sh` ran.
Other faults: Docker Compose doesn't pass mail port/TLS, sender name or expiry settings to the server; the test email reports success even if sending fails; `SMTP_SSL` is ignored while `SMTP_TLS` is on.
Also: `null` in some updates or a negative `skip`/`limit` causes a server error; a reset link follows its email address to another account; accounts and items without a creation time sort first.
I limited the CI check to `backend/` and the two deployment compose files, and added `AGENTS.md` and `CLAUDE.md`.
Before merging, run `gh actions-lock`: the new `spec.yml` workflow isn't in `.github/workflows/actions.lock`.
