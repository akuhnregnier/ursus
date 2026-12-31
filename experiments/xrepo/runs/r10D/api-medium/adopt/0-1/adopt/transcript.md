# 0-1 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Server in backend/ only; web app later. Template in /work/ursus/template. Branch `spec`. Nobody can answer questions. Don't run code."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
git status --short | head; git log --oneline | head -20; git branch -a; ls -a . backend docs /work/ursus/template /work/ursus/template/docs/spec /work/ursus/template/ci; cat /work/ursus/template/docs/spec/README.md
````
<details><summary>result, 6385 chars</summary>

````
7a48de7 Start
* main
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

/work/ursus/template/docs/spec:
.
..
README.md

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

- A folder in `product/` is a part of the product, a file is one subject in it; the files in `technical/` are arranged by subject too. `genera
... [3885 more characters]
````
</details>

**3. Bash** 
````
git ls-files backend .github compose*.yml .env scripts '*.md' | xargs wc -l
````
<details><summary>result, 3767 chars</summary>

````
    37 .agents/skills/library-skills/SKILL.md
    37 .claude/skills/library-skills/SKILL.md
    33 .claude/skills/ursus-adopt/SKILL.md
    19 .claude/skills/ursus-audit/SKILL.md
    12 .claude/skills/ursus-sync/SKILL.md
    18 .env
     4 .github/artifact-viewer.yml
    77 .github/dependabot.yml
    12 .github/latest-changes.yml
     2 .github/pr-push.yml
     3 .github/pr-submit.yml
   154 .github/workflows/actions.lock
    71 .github/workflows/bump-pre-commit-hooks.yml
    25 .github/workflows/coverage-status.yml
    52 .github/workflows/create-draft-release.yml
    41 .github/workflows/deploy-docker-compose.yml
    54 .github/workflows/deploy.yml
    22 .github/workflows/detect-conflicts.yml
    84 .github/workflows/guard-dependencies.yml
    28 .github/workflows/issue-manager.yml
   138 .github/workflows/playwright.yml
   114 .github/workflows/pre-commit.yml
    82 .github/workflows/prepare-release.yml
    69 .github/workflows/test-backend.yml
    29 .github/workflows/test-docker-compose.yml
    30 .github/workflows/zizmor.yml
    68 CONTRIBUTING.md
    88 README.md
     8 backend/.dockerignore
     8 backend/.gitignore
    65 backend/Dockerfile
   145 backend/README.md
    71 backend/alembic.ini
     0 backend/app/__init__.py
     1 backend/app/alembic/README
    86 backend/app/alembic/env.py
    25 backend/app/alembic/script.py.mako
     0 backend/app/alembic/versions/.keep
    37 backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
    69 backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
    90 backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
    54 backend/app/alembic/versions/e2412789c190_initialize_models.py
    31 backend/app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
     0 backend/app/api/__init__.py
    57 backend/app/api/deps.py
    14 backend/app/api/main.py
     0 backend/app/api/routes/__init__.py
   107 backend/app/api/routes/items.py
   123 backend/app/api/routes/login.py
    38 backend/app/api/routes/private.py
   232 backend/app/api/routes/users.py
    31 backend/app/api/routes/utils.py
     0 backend/app/core/__init__.py
    91 backend/app/core/config.py
    33 backend/app/core/db.py
    36 backend/app/core/security.py
    68 backend/app/crud.py
     0 backend/app/email-templates/new_account.html
     0 backend/app/email-templates/reset_password.html
     0 backend/app/email-templates/test_email.html
    23 backend/app/ini
... [1267 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat app/main.py app/api/main.py app/api/deps.py app/api/routes/*.py app/crud.py app/models.py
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
cd /work/full-stack-fastapi-template && cat backend/app/core/*.py backend/app/utils.py backend/app/initial_data.py backend/app/*_pre_start.py; ls -la backend/app backend/app/email-templates backend/scripts; head -c 3000 backend/app/email-templates/*; cat backend/app/alembic/env.py backend/app/alembic/versions/*.py
````
<details><summary>result, 2222 chars</summary>

````
<persisted-output>
Output too large (31.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/395ccfda-921e-4eb8-b713-1237e3e64067/tool-results/b3gnhbnt1.txt

Preview (first 2KB):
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

...
</persisted-output>
````
</details>

**6. Bash** 
````
cat .env compose.yml compose.override.yml compose.deploy.yml backend/Dockerfile backend/scripts/*.sh backend/pyproject.toml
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
cat README.md backend/README.md deployment.md development.md; cat /work/ursus/template/ci/*; ls /work/ursus/template/docs/spec
````
<details><summary>result, 22744 chars</summary>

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
... [20244 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend && cat tests/conftest.py tests/utils/*.py tests/api/routes/*.py; 
````
<details><summary>result, 2229 chars</summary>

````
<persisted-output>
Output too large (32.2KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/395ccfda-921e-4eb8-b713-1237e3e64067/tool-results/b5c5d4ah7.txt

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


...
</persisted-output>
````
</details>

**9. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/395ccfda-921e-4eb8-b713-1237e3e64067/tool-results/b3gnhbnt1.txt"
}
````
<details><summary>result, 30385 chars</summary>

````
1	import warnings
2	from typing import Literal, Self
3	
4	from pydantic import (
5	    EmailStr,
6	    HttpUrl,
7	    PostgresDsn,
8	    computed_field,
9	    field_validator,
10	    model_validator,
11	)
12	from pydantic_settings import BaseSettings, SettingsConfigDict
13	
14	
15	class Settings(BaseSettings):
16	    model_config = SettingsConfigDict(
17	        # Use top level .env file (one level above ./backend/)
18	        env_file="../.env",
19	        env_ignore_empty=True,
20	        extra="ignore",
21	    )
22	    API_V1_STR: str = "/api/v1"
23	    SECRET_KEY: str
24	    # 60 minutes * 24 hours * 8 days = 8 days
25	    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
26	    FRONTEND_HOST: str = "http://localhost:5173"
27	    FASTAPI_ENV: Literal["development"] | None = None
28	
29	    PROJECT_NAME: str
30	    SENTRY_DSN: HttpUrl | None = None
31	    DATABASE_URL: PostgresDsn
32	
33	    @field_validator("DATABASE_URL", mode="before")
34	    @classmethod
35	    def _use_psycopg_driver(cls, value: str | PostgresDsn) -> str:
36	        database_url = str(value)
37	        for scheme in ("postgres://", "postgresql://"):
38	            if database_url.startswith(scheme):
39	                return database_url.replace(scheme, "postgresql+psycopg://", 1)
40	        return database_url
41	
42	    SMTP_TLS: bool = True
43	    SMTP_SSL: bool = False
44	    SMTP_PORT: int = 587
45	    SMTP_HOST: str | None = None
46	    SMTP_USER: str | None = None
47	    SMTP_PASSWORD: str | None = None
48	    EMAILS_FROM_EMAIL: EmailStr | None = None
49	    EMAILS_FROM_NAME: str | None = None
50	
51	    @model_validator(mode="after")
52	    def _set_default_emails_from(self) -> Self:
53	        if not self.EMAILS_FROM_NAME:
54	            self.EMAILS_FROM_NAME = self.PROJECT_NAME
55	        return self
56	
57	    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48
58	
59	    @computed_field  # type: ignore[prop-decorator]
60	    @property
61	    def emails_enabled(self) -> bool:
62	        return bool(self.SMTP_HOST and self.EMAILS_FROM_EMAIL)
63	
64	    EMAIL_TEST_USER: EmailStr = "test@example.com"
65	    FIRST_SUPERUSER: EmailStr
66	    FIRST_SUPERUSER_PASSWORD: str
67	
68	    def _check_default_secret(self, var_name: str, value: str | None) -> None:
69	        if value == "changethis":
70	            message = (
71	                f'The value of {var_name} is "changethis", '
72	                "for security, please change it, at least for deployments."
73	            )
74	           
... [27885 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/395ccfda-921e-4eb8-b713-1237e3e64067/tool-results/b5c5d4ah7.txt"
}
````
<details><summary>result, 37032 chars</summary>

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
43	from sqlmodel import Session
44	
45	from app import crud
46	from app.models import Item, ItemCreate
47	from tests.utils.user import create_random_user
48	from tests.utils.utils import random_lower_string
49	
50	
51	def create_random_item(db: Session) -> Item:
52	    user = create_random_user(db)
53	    owner_id = user.id
54	    assert owner_id is not None
55	    title = random_lower_string()
56	    description = random_lower_string()
57	    item_in = ItemCreate(title=title, description=description)
58	    return crud.create_item(session=db, item_in=item_in, owner_id=owner_id)
59	from fastapi.testclient import TestClient
60	from sqlmodel import Session
61	
62	from app import crud
63	from app.core.config import settings
64	from app.models import User, UserCreate, UserUpdate
65	from tests.utils.utils import random_email, random_lower_string
66	
67	
68	def user_authentication_headers(
69	    *, client: TestClient, email: str, password: str
70	) -> dict[str, str]:
71	    data = {"username": email, "password": password}
72	
73	    r = client.post(f"{settings.API_V1_STR}/login/access-token", data=data)
74	    response = r.json()
75	    auth_token = response["a
... [34532 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template && cat deployment-docker-compose.md .github/workflows/deploy*.yml .github/workflows/test-backend.yml .pre-commit-config.yaml packages/react-email/emails/*; grep -rn "password-recovery\|reset-password\|token=\|/signup\|is_active\|access_token" frontend/src --include=*.ts* --exclude-dir=client | head -30; ls CLAUDE.md AGENTS.md; cat .gitignore
````
<details><summary>result, 20002 chars</summary>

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
... [17502 more characters]
````
</details>

**12. Bash** 
````
cat .fastapicloudignore .dockerignore .typos.toml 2>/dev/null; head -20 .github/workflows/actions.lock; grep -rn "status === \|status ===\|401\|403" frontend/src/main.tsx; which lychee markdownlint-cli2; git checkout -b spec && mkdir -p docs/spec/product docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp -r /work/ursus/template/ci . && ls ci docs/spec
````
<details><summary>result, 1231 chars</summary>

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
25:    [401, 403].includes(error.response?.status ?? 0)
/work/tools/bin/lychee
/work/tools/bin/markdownlint-cli2
Switched to a new branch 'spec'
ci:
check-spec.sh
github-workflow.yml
spec.markdownlint.json

docs/spec:
README.md
product
technical
````
</details>

I've read the server code, tests and deployment files. Now I'm writing the spec on branch `spec`.


**13. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec && cat > product/general.md <<'EOF'
# The product as a whole

## Rules

### Only a few things work without signing in

Without signing in, somebody can create an account, sign in, ask for a password reset link and set a new password with it.
The web app's pages, the interactive API documentation and the health check are public too, also in a deployment.
Development mode adds one more way, described under operation.
Everything else needs a signed-in, active account.

### Only admins manage other accounts

Listing, creating, changing and deleting accounts through account management, and sending a test email, are for admins only.
A user who isn't an admin can look up their own account by its identifier and no other one.

### Other programs can tell why a request was refused

A request without a sign-in is answered with status 401.
An invalid or expired sign-in is answered with 403.
A sign-in of a deleted account is answered with 404, one of a deactivated account with 400.

### The server never shows passwords with account data

The account data it returns holds neither the password nor its stored form.

### Lists come newest first and in portions

Accounts and items are ordered by the time they were created, newest first.
Entries from before that time was recorded have none and stand before all others.
A list returns 100 entries unless the caller asks for another number, and the caller can skip entries.
The server sets no highest number.

### The web app and the API share one address

The API stands under `/api/v1`.
In a browser, a web page from another address can read the server's answers only if it is the configured app address.
EOF
cat > product/accounts.md <<'EOF'
# Accounts and sign-in

## Goals

As a person I want my own account that I can get back into when I forget the password, so that my data stays with me.

## Rules

### Anyone can create an account

It takes an email address and a password, and a full name if wanted.
The account is active at once and is not an admin.
The address is not confirmed and no email is sent.
An address that already has an account is refused with a message that says so.

### A password has 8 to 128 characters

This applies when somebody creates an account, when an admin creates one, and when a password is changed by its user or reset by link.

### Email addresses and full names have at most 255 characters

The full name is optional.

### Passwords are stored only as hashes

A password kept in the older bcrypt form still works and is converted at the next sign-in.

### Sign-in takes email address and password

A wrong password and an unknown address get the same message.
A deactivated account with the right password is told that it is inactive.

### A sign-in lasts 8 days by default

Changing or resetting the password does not extend it.

### Users change their own name and email address

A new address takes effect at once, without confirmation and without asking for
... [9867 more characters]
````
<details><summary>result, 230 chars</summary>

````
🔍 0 Total (in 3ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
1
````
</details>

I can't start a separate agent here, so I'm checking the sentences against the code myself, reopening it as I go.


**14. Bash** 
````
cat backend/app/api/routes/users.py | sed -n 40,232p; cat backend/app/api/deps.py backend/app/main.py; sed -n 1,95p backend/app/core/config.py; cat .fastapicloudignore; grep -rn "docs_url\|frontend(" backend/app; cat frontend/.env; ls .venv backend/.venv 2>/dev/null | head; find / -path '*site-packages/fastapi/applications.py' 2>/dev/null | head -2
````

**15. Bash** 
````
cat backend/app/utils.py | sed -n 75,160p; cat backend/app/crud.py backend/app/core/db.py packages/react-email/ui/Layout.tsx; grep -o '{{[^}]*}}' backend/app/email-templates/new_account.html | sort | uniq -c; cat frontend/src/routes/reset-password.tsx | sed -n 45,75p
````
<details><summary>result, 8314 chars</summary>

````
        template_name="reset_password.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": email,
            "email": email_to,
            "valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS,
            "link": link,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_new_account_email(
    email_to: str, username: str, password: str
) -> EmailData:
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - New account for user {username}"
    html_content = render_email_template(
        template_name="new_account.html",
        context={
            "project_name": settings.PROJECT_NAME,
            "username": username,
            "password": password,
            "email": email_to,
            "link": settings.FRONTEND_HOST,
        },
    )
    return EmailData(html_content=html_content, subject=subject)


def generate_password_reset_token(email: str) -> str:
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
    now = datetime.now(UTC)
    expires = now + delta
    exp = expires.timestamp()
    encoded_jwt = jwt.encode(
        {"exp": exp, "nbf": now, "sub": email},
        settings.SECRET_KEY,
        algorithm=security.ALGORITHM,
    )
    return encoded_jwt


def verify_password_reset_token(token: str) -> str | None:
    try:
        decoded_token = jwt.decode(
            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
        )
        return str(decoded_token["sub"])
    except InvalidTokenError:
        return None
import uuid
from typing import Any

from sqlmodel import Session, select

from app.core.security import get_password_hash, verify_password
from app.models import Item, ItemCreate, User, UserCreate, UserUpdate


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
  
... [5814 more characters]
````
</details>
<details><summary>result, 12005 chars</summary>

````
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
        if existing_user and existing_user.id != current_user.id:
            raise HTTPException(
                status_code=409, detail="User with this email already exists"
            )
    user_data = user_in.model_dump(exclude_unset=True)
    current_user.sqlmodel_update(user_data)
    session.add(current_user)
    session.commit()
    session.refresh(current_user)
    return current_user


@router.patch("/me/password", response_model=Message)
def update_password_me(
    *, session: SessionDep, body: UpdatePassword, current_user: CurrentUser
) -> Any:
    """
    Update own password.
    """
    verified, _ = verify_password(body.current_password, current_user.hashed_password)
    if not verified:
        raise HTTPException(status_code=400, detail="Incorrect password")
    if body.current_password == body.new_password:
        raise HTTPException(
            status_code=400, detail="New password cannot
... [9505 more characters]
````
</details>

**16. Bash** 
````
python3 -I - <<'EOF'
def sub(f,a,b):
    s=open(f).read(); assert s.count(a)==1,(f,a); open(f,'w').write(s.replace(a,b))
p='docs/spec/'
sub(p+'product/accounts.md',"It stops working when the account's email address changes to another one.","It no longer resets that account once the account's email address has changed.")
sub(p+'technical/general.md',"### Idle connections stay open for 100 seconds behind Docker Compose","### Behind Docker Compose, idle connections stay open for 100 seconds by default")
sub(p+'product/administration.md',"an account created by an admin is told its address and password in an email with a link to the app.","an account created by an admin is sent an email with its address, its password and a link to the app.")
sub(p+'product/general.md',"Listing, creating, changing and deleting accounts through account management, and sending a test email, are for admins only.","Listing, creating, changing and deleting accounts through account management is for admins only.")
sub(p+'open.md',"From code comments: the reasons for the 100 seconds, the dummy check and the email export.","From comments and documents: the reasons for the 100 seconds, the dummy check and the email export.")
EOF
CODE="backend compose*.yml :!*.md" sh ci/check-spec.sh main
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up ursus spec and its CI check

Spec: none (setup)

Code: none (first spec)
````
<details><summary>result (error), 1513 chars</summary>

````
Exit code 1
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
67b5e82 Add the first spec for the server
 docs/spec/open.md                   | 66 +++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md       | 56 +++++++++++++++++++++++++++++++
 docs/spec/product/administration.md | 32 ++++++++++++++++++
 docs/spec/product/general.md        | 37 +++++++++++++++++++++
 docs/spec/product/items.md          | 21 ++++++++++++
 docs/spec/product/operation.md      | 40 ++++++++++++++++++++++
 docs/spec/technical/accounts.md     | 21 ++++++++++++
 docs/spec/technical/emails.md       |  8 +++++
 docs/spec/technical/general.md      | 25 ++++++++++++++
 9 files changed, 306 insertions(+)
0d9d076 Set up ursus spec and its CI check
 .github/workflows/spec.yml | 20 ++++++++++++++++++
 AGENTS.md                  |  1 +
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 138 insertions(+)
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 10 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

The first spec for the server is on branch `spec` in two local commits (spec and setup), not pushed; the web app isn't described yet.
It covers accounts and sign-in, administration, items, operation and the technical side; no code changed and none was run.
I couldn't start a separate checking agent, so I checked it myself: 2 sentences were too broad, both now narrowed.
**Look first:** any signed-in user can open anyone's item by its identifier (an existing test expects a refusal), and other users' item count includes everybody's items.
`docs/spec/open.md` has 10 questions, including my guessed goals and reasons; the spec check stays red until you answer them.
Other faults: empty (`null`) values, negative paging and duplicate addresses in development mode likely cause server errors; sign-in attempts aren't limited.
Also: Docker Compose deployment doesn't pass on the mail port or TLS settings, and the admin's reset-email preview probably fails on a malformed header.
Unverified: the new CI workflow has never run, and `.github/workflows/actions.lock` has no entry for it (update with `gh actions-lock`).
