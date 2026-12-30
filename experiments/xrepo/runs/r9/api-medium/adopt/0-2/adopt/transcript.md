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
git status --short | head; git log --oneline | head -15; git branch -a; ls -a . backend /work/ursus/template; ls docs/spec 2>/dev/null; find /work/ursus/template -type f
````
<details><summary>result, 885 chars</summary>

````
7966f0b Start
* main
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
cd /work/ursus/template; cat docs/spec/README.md ci/check-spec.sh ci/github-workflow.yml ci/spec.markdownlint.json
````
<details><summary>result, 10708 chars</summary>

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
... [8208 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; git ls-files backend .github scripts hooks compose*.yml .env .pre-commit-config.yaml; ls .github/workflows .claude .claude/skills .agents; cat AGENTS.md CLAUDE.md 2>/dev/null
````
<details><summary>result (error), 3247 chars</summary>

````
Exit code 1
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
backend/tests/scripts/__init__
... [747 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/main.py app/api/main.py app/api/deps.py app/api/routes/*.py app/core/*.py
````
<details><summary>result, 23874 chars</summary>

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
... [21374 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/models.py app/crud.py app/utils.py app/initial_data.py app/alembic/env.py app/alembic/versions/*.py
````
<details><summary>result, 22281 chars</summary>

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
... [19781 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/conftest.py tests/api/routes/*.py tests/crud/*.py tests/utils/*.py scripts/* Dockerfile README.md pyproject.toml
````
<details><summary>result, 2232 chars</summary>

````
<persisted-output>
Output too large (45.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/3af9db38-586e-4e16-9563-c49293cb5f97/tool-results/b2jmx0h2s.txt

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

**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml .pre-commit-config.yaml; cat .github/workflows/{test-backend,pre-commit,deploy,deploy-docker-compose,test-docker-compose,guard-dependencies}.yml
````
<details><summary>result, 23990 chars</summary>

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
... [21490 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md development.md deployment.md CONTRIBUTING.md; cat backend/app/email-templates/*.html | grep -v '^\s*<' | head -40; ls packages packages/* ; git config user.name; git config user.email
````
<details><summary>result, 15878 chars</summary>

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
... [13378 more characters]
````
</details>

**10. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/3af9db38-586e-4e16-9563-c49293cb5f97/tool-results/b2jmx0h2s.txt"
}
````
<details><summary>result, 53307 chars</summary>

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
... [50807 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; cat deployment-docker-compose.md; cat backend/app/email-templates/*.html | sed 's/<[^>]*>/ /g' | tr -s ' \n' ; ls packages/react-email/emails; cat scripts/test.sh scripts/test-local.sh scripts/generate-client.sh hooks/post_gen_project.py; git check-ignore -v .claude; git ls-files .claude | head
````
<details><summary>result, 10252 chars</summary>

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
... [7752 more characters]
````
</details>

I've read the whole backend, its tests and the deploy files. Next I'm checking a few CI details and library behaviour, then writing the spec.


**12. Bash** 
````
cd /work/full-stack-fastapi-template; head -40 .github/workflows/actions.lock; cat .github/dependabot.yml; grep -n -A8 'typos' pyproject.toml; ls _typos.toml .typos.toml; ls -la .claude/skills .agents/skills; git status --short; ls -d .venv /usr/lib/python3*/site-packages; find / -type d \( -name fastapi -o -name sqlmodel -o -name pydantic -o -name emails \) -path '*site-packages*' 2>/dev/null | head; which lychee markdownlint-cli2
````
<details><summary>result, 5735 chars</summary>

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
version: 2
updates:
  # GitHub Actions
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: "monthly"
    cooldown:
      default-days: 7
    commit-message:
      prefix: ⬆
    labels:
      - "internal"
      - "dependencies"
      - "github_actions"
    groups:
      github-actions:
        patterns:
          - "*"
  # Python uv
  - package-ecosystem: uv
    directory: /
    schedule:
      interval: "monthly"
    cooldown:
      default-days: 7
    commit-message:
      prefix: ⬆
    labels: [dependencies, internal]
    groups:
      python-packages:
        patterns:
          - "*"
  # bun
  - package-ecosystem: bun
    directory: /
    schedule:
      interval: "monthly"
    cooldown:
      default-days: 7
    commit-message:
      prefix: ⬆
    labels: [dependencies, internal]
    ignore:
      - dependency-name: "@hey-api/open
... [3235 more characters]
````
</details>

**13. Bash** 
````
B=/root/.cache/uv/archive-v0; F=$B/WGFz2-38Fl5vazIt/lib/python3.14/site-packages; ls $F | head -40; grep -n "def frontend" -A90 $F/fastapi/routing.py | grep -v '^\d*-\s*$' | head -150; grep -n "def validate_email" -A75 $F/pydantic/networks.py | tail -35; grep version $B/WGFz2*/lib/python3.14/site-packages/fastapi/__init__.py; grep -A2 'name = "fastapi"$' /work/full-stack-fastapi-template/uv.lock; cat /work/full-stack-fastapi-template/.fastapicloudignore /work/full-stack-fastapi-template/.dockerignore
````
<details><summary>result, 5904 chars</summary>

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
2899-        Serve a static frontend build as low-priority routes.
2900-
2901-        Use this for frontend tools that build static files into a directory,
2902-        such as `dist`. **FastAPI** path operations are checked first, and
2903-        the frontend files are checked only if no normal route matched.
2904-
2905-        A
... [3404 more characters]
````
</details>

**14. Bash** 
````
F=/root/.cache/uv/archive-v0/WGFz2-38Fl5vazIt/lib/python3.14/site-packages/fastapi; grep -n "fallback\|def _is_frontend\|accept\|text/html" $F/routing.py | head -60; B=$(find /root/.cache/uv -path '*site-packages/emails/backend/smtp/backend.py' | head -1); echo $B; [ -n "$B" ] && sed -n 80,200p $B
````
<details><summary>result (error), 2368 chars</summary>

````
Exit code 1
2064:        fallback: Literal["auto", "index.html", "404.html"] | None,
2067:        self.fallback = fallback
2079:        if check_dir and fallback in {"index.html", "404.html"}:
2080:            self._check_fallback_file(fallback)
2082:    def _check_fallback_file(self, fallback: str) -> None:
2083:        _, stat_result = self.lookup_path(fallback)
2086:                f"Frontend fallback file '{fallback}' does not exist in "
2121:        if self.fallback == "404.html" or (
2122:            self.fallback == "auto" and await self._fallback_file_exists("404.html")
2124:            return await self._fallback_response("404.html", scope, status_code=404)
2127:            self.fallback == "index.html"
2129:                self.fallback == "auto"
2130:                and await self._fallback_file_exists("index.html")
2133:            return await self._fallback_response("index.html", scope, status_code=200)
2164:    async def _fallback_file_exists(self, fallback: str) -> bool:
2165:        _, stat_result = await run_in_threadpool(self.lookup_path, fallback)
2168:    async def _fallback_response(
2169:        self, fallback: str, scope: Scope, *, status_code: int
2171:        full_path, stat_result = await run_in_threadpool(self.lookup_path, fallback)
2174:                f"Frontend fallback file '{fallback}' does not exist in "
2183:def _iter_accept_media_types(accept: str) -> Iterator[tuple[str, float]]:
2184:    for raw_value in accept.split(","):
2200:def _is_frontend_navigation_request(scope: Scope) -> bool:
2202:    for media_type, quality in _iter_accept_media_types(
2203:        request.headers.get("accept", "")
2205:        if media_type in {"text/html", "application/xhtml+xml"} and quality != 0:
2216:        fallback: Literal["auto", "index.html", "404.html"] | None = "auto",
2219:        if fallback not in {"auto", "index.html", "404.html", None}:
2221:                "fallback must be 'auto', 'index.html', '404.html', or None"
2226:            directory=directory, fallback=fallback, check_dir=check_dir
2291:        fallback: Literal["auto", "index.html", "404.html"] | None = "auto",
2298:                fallback=fallback,
2878:        fallback: Annotated[
2882:                The fallback file behavior for missing frontend paths.
2943:            fallback=fallback,
3429:            await websocket.accept()
````
</details>

**15. Bash** 
````
find /root/.cache/uv /work -type d -name emails -path '*site-packages*' | head; grep -rn "fail_silently" $(find /root/.cache/uv -type d -path '*site-packages/emails' | head -1) | head; grep -rn "def validate_header\|HEADER_RE = \|Invalid HTTP header name" $(find /root/.cache/uv -type d -path '*site-packages/uvicorn' | head -1) | head
````
<details><summary>result, 395 chars</summary>

````
/root/.cache/uv/archive-v0/cIUR9m-BB7Fh-G0I/lib/python3.14/site-packages/uvicorn/protocols/http/httptools_impl.py:32:HEADER_RE = re.compile(b'[\x00-\x1f\x7f()<>@,;:\\[\\]={} \t\\\\"]')
/root/.cache/uv/archive-v0/cIUR9m-BB7Fh-G0I/lib/python3.14/site-packages/uvicorn/protocols/http/httptools_impl.py:512:                    raise RuntimeError("Invalid HTTP header name.")  # pragma: full coverage
````
</details>

**16. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; grep -rnE "status|401|403|404" --include=*.ts --include=*.tsx . | grep -v "^./client\|routeTree" | head -20
````
<details><summary>result, 118 chars</summary>

````
./main.tsx:25:    [401, 403].includes(error.response?.status ?? 0)
./components/Common/NotFound.tsx:13:            404
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template && git checkout -qb spec && mkdir -p docs/spec/product docs/spec/technical && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp -r /work/ursus/template/ci . && python3 - <<'E'
s=open('/work/ursus/template/ci/github-workflow.yml').read()
s=s.replace("on: pull_request\n","on: pull_request\npermissions:\n  contents: read\n")
s=s.replace("fetch-depth: 0 # the check looks at every commit of the pull request\n","fetch-depth: 0 # the check looks at every commit of the pull request\n          persist-credentials: false\n")
s=s.replace('      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"\n','''      - run: sh ci/check-spec.sh "origin/$GITHUB_BASE_REF"
        env:
          # The spec covers the server; widen this when the web app has one too
          CODE: "backend compose*.yml .env :!*.md"
''')
s=s.replace("# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.\n","")
open('.github/workflows/spec.yml','w').write(s)
E
printf '# Instructions for agents\n\nBefore you change anything, read `docs/spec/README.md`: it says what the product has to do and how code and spec are kept together.\n' > AGENTS.md
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commit -qm "Set up ursus spec and its CI check

Spec: none (setup)

cd docs/spec
cat > product/general.md <<'E'
# The server as a whole

This spec covers the server: what the web app and other programs can ask of it.
The screens of the web app aren't described yet.

## Goals

As a team that starts a product, we want accounts, sign-in and a first kind of stored content ready to use, so that we can build our own features on them.

## Rules

### There are two kinds of account

Every account is either an ordinary user or an administrator.
Only an administrator can manage other people's accounts and send a test email.

### Only signing up, signing in and recovering a password are open to anyone

The health check, the description of the programming interface and the web app are open to anyone too.
Everything else in a server that runs for real needs a signed-in, active account.

### A refusal tells programs what kind it is

An invalid or expired sign-in and a missing right are answered as "forbidden" (403).
Something that doesn't exist is "not found" (404), and so is a valid sign-in of an account that was deleted.
A valid sign-in of a deactivated account is a "bad request" (400).
A request with missing or badly formed values is refused as invalid (422).
The web app signs a person out on "forbidden".

### Lists come newest first and in pages

A list of accounts or items starts with the newest.
The caller can skip entries and set how many to get; without saying, it gets 100.
The list also gives a total count.
E
cat > product/accounts.md <<'E'
# Accounts

## Goals

As a visitor I want 
... [11192 more characters]
````
<details><summary>result (error), 239 chars</summary>

````
Exit code 1
🔍 0 Total (in 0s) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
````
</details>

Only the open questions are left in the check. Now I'm testing the sentences against the code again and fixing the ones that don't hold.


**18. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec && python3 - <<'E'
def sub(f,a,b):
    s=open(f).read(); assert a in s,(f,a); open(f,'w').write(s.replace(a,b,1))
g='product/general.md'
sub(g,'''An invalid or expired sign-in and a missing right are answered as "forbidden" (403).
Something that doesn't exist is "not found" (404), and so is a valid sign-in of an account that was deleted.''','''A request without any sign-in is "unauthorised" (401).
A damaged or expired sign-in and a missing right are "forbidden" (403).
A missing item is "not found" (404), and so is a missing account when an administrator asks for it.
A valid sign-in of an account that was deleted is "not found" too.''')
sub(g,'''A request with missing or badly formed values is refused as invalid (422).
The web app signs a person out on "forbidden".
''','')
sub(g,"A list of accounts or items starts with the newest.","A list of accounts or items starts with the newest, as far as their creation dates are known.")
a='product/accounts.md'
sub(a,"Deleting an account removes its items too.\nAn administrator can't delete themselves.","Deleting an account removes its items too.")
sub(a,"### A password is never given out\n\nNo answer of the programming interface contains a password or its stored form.","### Account details never include the password\n\nWhat the server tells about an account holds neither the password nor its stored form.")
s='product/sign-in.md'
sub(s,"### A sign-in lasts eight days","### A sign-in lasts eight days by default")
sub(s,"After that the user signs in again.\nWhoever runs the server can set another duration.","After that the user signs in again.")
sub(s,"when an account is made or the password is reset","at sign-up, in a new account from an administrator and at a reset")
sub(s,"The link leads to the web app and works for 48 hours.\nWhoever runs the server can set another duration.","The link leads to the web app and by default works for 48 hours.")
sub('product/emails.md',"The sender name is the project's name unless another one is set.","By default the sender name is the project's name.")
t='technical/general.md'
sub(t,"### Data is kept in PostgreSQL\n","### Data is kept in PostgreSQL\n\nAny provider of a PostgreSQL database will do.\n")
sub(t,"### The programming interface lives under /api/v1\n\nThe web app and the server share one address.","### The programming interface lives under /api/v1\n\nPrograms that use the server rely on these addresses.\nThe web app and the server share one address.")
o='open.md'
sub(o,'"A password has at least 8 and at most 128 characters when an account is made or the password is reset".','"A password has at least 8 and at most 128 characters at sign-up, in a new account from an administrator and at a reset".')
sub(o,"The development-only account creation has no limits either.","The development-only account creation checks neither the password nor the form of the address.")
E
cd ../..; sh ci/check-spec.sh main; grep -c '^## ' docs/spe
... [261 more characters]
````
<details><summary>result, 17265 chars</summary>

````
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 11 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
11
e9bfb40 Describe the server in the first spec
 docs/spec/open.md              | 75 ++++++++++++++++++++++++++++++++++++++++++
 docs/spec/product/accounts.md  | 48 +++++++++++++++++++++++++++
 docs/spec/product/emails.md    | 25 ++++++++++++++
 docs/spec/product/general.md   | 34 +++++++++++++++++++
 docs/spec/product/items.md     | 24 ++++++++++++++
 docs/spec/product/operation.md | 46 ++++++++++++++++++++++++++
 docs/spec/product/sign-in.md   | 40 ++++++++++++++++++++++
 docs/spec/technical/emails.md  |  8 +++++
 docs/spec/technical/general.md | 31 +++++++++++++++++
 docs/spec/technical/sign-in.md | 16 +++++++++
 10 files changed, 347 insertions(+)
bdde4c1 Set up ursus spec and its CI check
 .github/workflows/spec.yml | 20 ++++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 140 insertions(+)
7966f0b Start
 .agents/skills/fastapi                             |    1 +
 .agents/skills/library-skills/.library-skills.json |    4 +
 .agents/skills/library-skills/SKILL.md             |   37 +
 .agents/skills/sqlmodel                            |    1 +
 .claude/skills/fastapi                             |    1 +
 .claude/skills/library-skills/.library-skills.json |    4 +
 .claude/skills/library-skills/SKILL.md             |   37 +
 .claude/skills/sqlmodel                            |    1 +
 .claude/skills/ursus-adopt/SKILL.md                |   28 +
 .claude/skills/ursus-audit/SKILL.md                |   19 +
 .claude/skills/ursus-sync/SKILL.md                 |   12 +
 .dockerignore                                      |   10 +
 .env                                               |   18 +
 .fastapicloudignore                                |    2 +
 .gitattributes                                     |    2 +
 .github/artifact-viewer.yml                        |    4 +
 .github/dependabot.yml                             |   77 +
 .github/latest-changes.yml                         |   12 +
 .github/pr-push.yml                                |    2 +
 .github/pr-submit.yml     
... [14765 more characters]
````
</details>

On branch `spec` (two commits, not pushed) the server's accounts, sign-in, items, emails and operation are described; the web app's screens aren't, and only the code was read, not run.
**Look first:** in `docs/spec/open.md` (10 faults and 1 check of my guesses), any signed-in user can read any item by its ID, and deployment preparation can create an administrator with password `changethis`.
In my check, 6 of 20 sentences were wrong; I corrected them and 3 others.
Other faults: `null` title or email, negative paging, or a recovery token used as sign-in likely cause server errors; refused input is probably echoed back, passwords included; page size has no maximum; sign-in attempts aren't limited.
Also: `SMTP_SSL` is ignored unless `SMTP_TLS` is off; Docker Compose doesn't pass on SMTP port/TLS or expiry settings; undated old entries likely list first.
Unsure: goals and reasons (mostly guessed), and recovery answers when the mail server fails (not checked).
Setup: I added `AGENTS.md`, `ci/` and `.github/workflows/spec.yml`, limited to `backend`, Compose files and `.env`; `actions.lock` isn't updated for it.
The spec check's links and Markdown pass; it stays red until `open.md` is answered and deleted.
