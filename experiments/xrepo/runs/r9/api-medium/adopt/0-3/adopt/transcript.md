# 0-3 / adopt


**1. Skill** 
````
{
 "skill": "ursus-adopt",
 "args": "Server in backend/ only. template/ is at /work/ursus/template. Web app comes later. Work on branch spec. Nobody can answer questions."
}
````
<details><summary>result, 28 chars</summary>

````
Launching skill: ursus-adopt
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template; git status; git log --oneline | head -30; git branch -a; ls -a . docs backend /work/ursus/template /work/ursus/template/docs/spec /work/ursus/template/ci .github/workflows
````
<details><summary>result (error), 1132 chars</summary>

````
Exit code 2
On branch main
nothing to commit, working tree clean
c9103ec Start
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
````
</details>

**3. Bash** 
````
cd /work/ursus/template; cat docs/spec/README.md ci/*; ls -R skills; cd /work/full-stack-fastapi-template; ls -a .claude .claude/skills .agents; ls -la .claude/skills/*; cat AGENTS.md CLAUDE.md 2>/dev/null; git ls-files backend | xargs wc -l
````
<details><summary>result, 14277 chars</summary>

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
... [11777 more characters]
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
cd /work/full-stack-fastapi-template/backend; cat app/core/*.py app/crud.py app/models.py app/utils.py app/initial_data.py app/backend_pre_start.py app/tests_pre_start.py 2>&1; cat scripts/*.sh Dockerfile alembic.ini app/alembic/env.py app/alembic/versions/*.py
````
<details><summary>result, 2222 chars</summary>

````
<persisted-output>
Output too large (30.6KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/b4uffz1el.txt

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
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml; cat backend/pyproject.toml; wc -c backend/app/email-templates/*; ls -R packages hooks scripts | head -40; cat .gitignore; git ls-files .claude .agents
````
<details><summary>result, 11446 chars</summary>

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
... [8946 more characters]
````
</details>

**7. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/b4uffz1el.txt"
}
````
<details><summary>result, 35419 chars</summary>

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
... [32919 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat tests/api/routes/*.py tests/crud/test_user.py tests/conftest.py tests/utils/*.py; cat README.md
````
<details><summary>result, 2152 chars</summary>

````
<persisted-output>
Output too large (41.8KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/bxdsoj4we.txt

Preview (start and end):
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
[… 39.9KB omitted …]
```python
SQLModel.metadata.create_all(engine)
```

and comment the line in the file `scripts/prestart.sh` that contains:

```console
$ alembic upgrade head
```

If you don't want to start with the default models and want to remove them / modify them, from the beginning, without having any previous revision, you can remove the revision files (`.py` Python files) under `./backend/app/alembic/versions/`. And then create a first migration as described above.

## Email Templates

The email templates are written with [React Email](https://react.email) in `./packages/react-email/`. The `emails` directory holds one component per email and the `ui` directory holds the shared components (layout, heading, button, link, callout).

The rendered HTML in `./backend/app/email-templates/` is generated from those components. It is what the application sends and should not be edited by hand.

To preview the emails while editing them, start the dev server from the root of the project:

```console
$ bun run email:dev
```

Values coming from the backend are declared as Jinja placeholders in the component props, for example `username = "{{ username }}"`. The context for each email is built in `generate_*_email()` in `./backend/app/utils.py`, so a new placeholder needs to be added there too.

Once you are done, regenerate the templates used by the application:

```console
$ bun run email:export
```
</persisted-output>
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; cat README.md development.md deployment.md; cat deployment-docker-compose.md | head -150; cat CONTRIBUTING.md | head -60; cat hooks/post_gen_project.py scripts/test*.sh .pre-commit-config.yaml; cat .github/workflows/{deploy,deploy-docker-compose,test-backend,test-docker-compose,pre-commit,guard-dependencies}.yml
````
<details><summary>result, 2219 chars</summary>

````
<persisted-output>
Output too large (36.1KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/bqzq5smbg.txt

Preview (start and end):
# Full Stack FastAPI Template

[![Test Docker Compose](../../actions/workflows/test-docker-compose.yml/badge.svg)](../../actions/workflows/test-docker-compose.yml)
[![Test Backend](../../actions/workflows/test-backend.yml/badge.svg)](../../actions/workflows/test-backend.yml)

## Technology Stack and Features

- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python backend API.
  - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) for the Python SQL database interactions (ORM).
[… 34.2KB omitted …]
                continue;
              }

              const files = await github.paginate(github.rest.pulls.listFiles, {
                owner: context.repo.owner,
                repo: context.repo.repo,
                pull_number: pr.number,
                per_page: 100,
              });

              const changesDependencies = files.some(file =>
                dependencyFiles.has(file.filename) ||
                dependencyFiles.has(file.previous_filename)
              );
              if (!changesDependencies) {
                continue;
              }

              await github.rest.issues.createComment({
                owner: context.repo.owner,
                repo: context.repo.repo,
                issue_number: pr.number,
                body: `This PR modifies dependency files, which is restricted to members of the **${context.repo.owner}** organization on GitHub.\n\nIf you need a dependency change, please [open a discussion](https://github.com/${context.repo.owner}/${context.repo.repo}/discussions/new) describing what you need and why.\n\nClosing this PR automatically.`
              });

              await github.rest.pulls.update({
                owner: context.repo.owner,
                repo: context.repo.repo,
                pull_number: pr.number,
                state: 'closed'
              });

              console.log(`Closed PR #${pr.number}: dependency changes are restricted to organization members.`);
            }
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/*.tsx packages/react-email/ui/Layout.tsx packages/react-email/package.json; grep -rn "token\|reset-password\|signup\|password" frontend/src/routes/{reset-password,signup,login,recover-password}*.tsx | head -30; grep -n "minLength\|maxLength\|FRONTEND\|reset-password" -r backend/app/utils.py
````
<details><summary>result, 10207 chars</summary>

````
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Callout, Detail } from "../ui/Callout"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type NewAccountProps = {
  project_name: string
  username: string
  password: string
  link: string
}

export default function NewAccount({
  project_name = "{{ project_name }}",
  username = "{{ username }}",
  password = "{{ password }}",
  link = "{{ link }}",
}: NewAccountProps) {
  return (
    <Layout
      title={`${project_name} - New account`}
      preview={`Your ${project_name} account is ready`}
      project_name={project_name}
    >
      <Heading>Welcome to {project_name}!</Heading>
      <Text style={bodyTextStyle}>Hi,</Text>
      <Text style={bodyTextStyle}>
        Your account has been successfully created and is ready to use. These
        are your credentials:
      </Text>
      <Callout>
        <Detail label="Username" value={username} />
        <Detail label="Password" value={password} />
      </Callout>
      <Text style={bodyTextStyle}>
        Get started by signing in to your dashboard:
      </Text>
      <LinkButton href={link}>Go to Dashboard</LinkButton>
      <Text style={supportingTextStyle}>
        Or copy and paste this link into your browser:
        <br />
        <Link href={link}>{link}</Link>
      </Text>
      <Text style={supportingTextStyle}>
        For security reasons, change your password after your first sign in.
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
import { Text } from "@react-email/components"
import { LinkButton } from "../ui/Button"
import { Heading } from "../ui/Heading"
import { Layout } from "../ui/Layout"
import { Link } from "../ui/Link"

type ResetPasswordProps = {
  project_name: string
  username: string
  link: string
  valid_hours: string
}

export default function ResetPassword({
  project_name = "{{ project_name }}",
  username = "{{ username }}",
  link = "{{ link }}",
  valid_hours = "{{ valid_hours }}",
}: ResetPasswordProps) {
  return (
    <Layout
      title={`${project_name} - Password recovery`}
      preview={`Reset your ${project_name} password`}
      project_name={project_name}
    >
      <Heading>Reset yo
... [7707 more characters]
````
</details>

Still reading the server: the code is done, and next are its tests and documents, before I write the spec.


**11. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/bxdsoj4we.txt"
}
````
<details><summary>result, 48211 chars</summary>

````
1	import uuid
2	
3	from fastapi.testclient import TestClient
4	from sqlmodel import Session
5	
6	from app.core.config import settings
7	from tests.utils.item import create_random_item
8	
9	
10	def test_create_item(
11	    client: TestClient, superuser_token_headers: dict[str, str]
12	) -> None:
13	    data = {"title": "Foo", "description": "Fighters"}
14	    response = client.post(
15	        f"{settings.API_V1_STR}/items/",
16	        headers=superuser_token_headers,
17	        json=data,
18	    )
19	    assert response.status_code == 200
20	    content = response.json()
21	    assert content["title"] == data["title"]
22	    assert content["description"] == data["description"]
23	    assert "id" in content
24	    assert "owner_id" in content
25	
26	
27	def test_read_item(
28	    client: TestClient, superuser_token_headers: dict[str, str], db: Session
29	) -> None:
30	    item = create_random_item(db)
31	    response = client.get(
32	        f"{settings.API_V1_STR}/items/{item.id}",
33	        headers=superuser_token_headers,
34	    )
35	    assert response.status_code == 200
36	    content = response.json()
37	    assert content["title"] == item.title
38	    assert content["description"] == item.description
39	    assert content["id"] == str(item.id)
40	    assert content["owner_id"] == str(item.owner_id)
41	
42	
43	def test_read_item_not_found(
44	    client: TestClient, superuser_token_headers: dict[str, str]
45	) -> None:
46	    response = client.get(
47	        f"{settings.API_V1_STR}/items/{uuid.uuid4()}",
48	        headers=superuser_token_headers,
49	    )
50	    assert response.status_code == 404
51	    content = response.json()
52	    assert content["detail"] == "Item not found"
53	
54	
55	def test_read_item_not_enough_permissions(
56	    client: TestClient, normal_user_token_headers: dict[str, str], db: Session
57	) -> None:
58	    item = create_random_item(db)
59	    response = client.get(
60	        f"{settings.API_V1_STR}/items/{item.id}",
61	        headers=normal_user_token_headers,
62	    )
63	    assert response.status_code == 403
64	    content = response.json()
65	    assert content["detail"] == "Not enough permissions"
66	
67	
68	def test_read_items(
69	    client: TestClient, superuser_token_headers: dict[str, str], db: Session
70	) -> None:
71	    create_random_item(db)
72	    create_random_item(db)
73	    response = client.get(
74	        f"{settings.API_V1_STR}/items/",
75	        headers=superuser_token_headers,
76	    )
77	    as
... [45711 more characters]
````
</details>

**12. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/a50b118a-ab4b-4b1a-a09e-107f3bfd4049/tool-results/bqzq5smbg.txt"
}
````
<details><summary>result, 40908 chars</summary>

````
1	# Full Stack FastAPI Template
2	
3	[![Test Docker Compose](../../actions/workflows/test-docker-compose.yml/badge.svg)](../../actions/workflows/test-docker-compose.yml)
4	[![Test Backend](../../actions/workflows/test-backend.yml/badge.svg)](../../actions/workflows/test-backend.yml)
5	
6	## Technology Stack and Features
7	
8	- ⚡ [**FastAPI**](https://fastapi.tiangolo.com) for the Python backend API.
9	  - 🧰 [SQLModel](https://sqlmodel.tiangolo.com) for the Python SQL database interactions (ORM).
10	  - 🔍 [Pydantic](https://docs.pydantic.dev), used by FastAPI, for the data validation and settings management.
11	  - 💾 [PostgreSQL](https://www.postgresql.org) as the SQL database.
12	- 🚀 [React](https://react.dev) for the frontend.
13	  - 🧩 Built into the backend application and served by FastAPI on the same domain as the API.
14	  - 💃 Using TypeScript, hooks, [Vite](https://vitejs.dev), and other parts of a modern frontend stack.
15	  - 🎨 [Tailwind CSS](https://tailwindcss.com) and [shadcn/ui](https://ui.shadcn.com) for the frontend components.
16	  - 🤖 An automatically generated frontend client.
17	  - 🧪 [Playwright](https://playwright.dev) for end-to-end testing.
18	  - 🦇 Dark mode support.
19	- ☁️ [FastAPI Cloud](https://fastapicloud.com) for deployment.
20	- 🐋 [Docker Compose](https://www.docker.com) for local services and self-hosted deployment.
21	  - 📞 [Traefik](https://traefik.io) as a reverse proxy with automatic HTTPS.
22	- 🔒 Secure password hashing by default.
23	- 🔑 JWT (JSON Web Token) authentication.
24	- 📫 Email-based password recovery.
25	- ✉️ [React Email](https://react.email) for email templates.
26	- 📬 [Mailpit](https://mailpit.axllent.org) for local email testing during development.
27	- ✅ Tests with [Pytest](https://pytest.org).
28	- 🏭 CI (continuous integration) and CD (continuous deployment) based on GitHub Actions.
29	
30	### Dashboard Login
31	
32	![Dashboard login screenshot](img/login.png)
33	
34	### Dashboard - Admin
35	
36	![Admin dashboard screenshot](img/dashboard.png)
37	
38	### Dashboard - Items
39	
40	![Items dashboard screenshot](img/dashboard-items.png)
41	
42	### Dashboard - Dark Mode
43	
44	![Dark mode dashboard screenshot](img/dashboard-dark.png)
45	
46	### React Email Templates
47	
48	![Email templates screenshot](img/react-email.png)
49	
50	### Mailpit - Local Email Testing
51	
52	![Mailpit screenshot](img/mailpit.png)
53	
54	### Interactive API Documentation
55	
56	![API docs](img/docs.png)
57	
58	## How to Use It
59	
... [38408 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; cat .fastapicloudignore .dockerignore backend/.dockerignore .github/workflows/playwright.yml | head -80; grep -rn "private\|FASTAPI_ENV" --include=*.ts --include=*.yml --include=*.md . | grep -v node_modules | head -30; grep -n "frontend\|FASTAPI" .gitignore; which lychee markdownlint-cli2
````
<details><summary>result, 9292 chars</summary>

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
name: Playwright Tests

on:
  push:
    branches:
    - master
  pull_request:
  workflow_dispatch:
    inputs:
      debug_enabled:
        description: 'Run the build with tmate debugging enabled (https://github.com/marketplace/actions/debugging-with-tmate)'
        required: false
        default: 'false'

permissions:
  contents: read

jobs:
  changes:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    # Set job outputs to values from filter step
    outputs:
      changed: ${{ steps.filter.outputs.changed }}
    steps:
    - uses: actions/checkout@v7.0.1
      with:
        fetch-depth: 2
        persist-credentials: false
    # For pull requests it's not necessary to checkout the code but for the main branch it is
    - uses: dorny/paths-filter@v4.0.3
      id: filter
      with:
        filters: |
          changed:
            - backend/**
            - frontend/**
            - .env
            - compose*.yml
            - .github/workflows/playwright.yml

  test-playwright:
    needs:
      - changes
    if: ${{ needs.changes.outputs.changed == 'true' }}
    timeout-minutes: 15
    runs-on: ubuntu-latest
    strategy:
      matrix:
        shardIndex: [1, 2, 3, 4]
        shardTotal: [4]
      fail-fast: false
    steps:
    - uses: actions/checkout@v7.0.1
      with:
        persist-credentials: false
    - uses: oven-sh/setup-bun@v2.2.0
      with:
        bun-version: 1.3.12
    - uses: actions/setup-python@v7.1.0
./deployment-docker-compose.md:67:Use a self-hosted runner only for a repository whose contributors and workflow code you trust. GitHub recommends using self-hosted runners with private repositories because workflows execute directly on the runner machine.
./release-notes.md:103:* ♻️ Use `FASTAPI_ENV` for development. PR [#2427](https://github.com/fastapi/full-stack-fastapi-template/pull/2427) by [@tiangolo](https://github.com/tiangolo).
./release-notes.md:150:* 👷 Improve workflows for private repos. PR [#2394](https://github.com/fastapi/full-stack-fastapi-template/pull/2394) by [@tiangolo](https://github.com/tiangolo).
./release-notes.md:493:* ✨ Add private, local only, API for usage in E2E tests. PR [#1429](https://github.com/fastapi/full-stack-fastapi-template/pull
... [6792 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn "401\|403\|404\|User not found" frontend/src --include=*.ts* | grep -v src/client | head; grep -n -i "uuid\|argon\|bcrypt\|private api\|react.email\|same origin\|single origin\|serve.*frontend\|FASTAPI_ENV\|unique_id\|operation id" release-notes.md | head -50
````
<details><summary>result, 2122 chars</summary>

````
frontend/src/main.tsx:25:    [401, 403].includes(error.response?.status ?? 0)
frontend/src/components/Common/NotFound.tsx:13:            404
21:* 📝 Update README.md with Mailpit and React Email. PR [#2452](https://github.com/fastapi/full-stack-fastapi-template/pull/2452) by [@alejsdev](https://github.com/alejsdev).
55:* ⬆ Update pwdlib[argon2,bcrypt] requirement from >=0.3.0 to >=0.3.1. PR [#2468](https://github.com/fastapi/full-stack-fastapi-template/pull/2468) by [@dependabot[bot]](https://github.com/apps/dependabot).
91:* ✨ Add react-email for email templates. PR [#2421](https://github.com/fastapi/full-stack-fastapi-template/pull/2421) by [@alejsdev](https://github.com/alejsdev).
103:* ♻️ Use `FASTAPI_ENV` for development. PR [#2427](https://github.com/fastapi/full-stack-fastapi-template/pull/2427) by [@tiangolo](https://github.com/tiangolo).
115:* ♻️ Serve frontend from FastAPI. PR [#2393](https://github.com/fastapi/full-stack-fastapi-template/pull/2393) by [@tiangolo](https://github.com/tiangolo).
243:* ✨ Use pwdlib with Argon2 by default, adding logic (and tests) to autoupdate old passwords using Bcrypt. PR [#2104](https://github.com/fastapi/full-stack-fastapi-template/pull/2104) by [@tiangolo](https://github.com/tiangolo).
461:* ⬆ Bump bcrypt from 4.0.1 to 4.3.0 in /backend. PR [#1601](https://github.com/fastapi/full-stack-fastapi-template/pull/1601) by [@dependabot[bot]](https://github.com/apps/dependabot).
555:* The backend and frontend on Docker Compose now listen on the same port as the local development servers, this way you can stop the Docker Compose services and run the local development servers without changing the frontend configuration.
618:* UUIDs for database keys.
650:* ♻️ Regenerate client to use UUID instead of id integers and update frontend. PR [#1281](https://github.com/tiangolo/full-stack-fastapi-template/pull/1281) by [@rehanabdul](https://github.com/rehanabdul).
657:* ♻️ Edit refactor db models to use UUID's instead of integer ID's. PR [#1259](https://github.com/tiangolo/full-stack-fastapi-template/pull/1259) by [@estebanx64](https://github.com/estebanx64).
````
</details>

**15. MarkChapter** 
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

**16. Bash** 
````
git checkout -q -b spec && mkdir -p docs/spec/product/{accounts,items} docs/spec/technical ci && cp /work/ursus/template/docs/spec/README.md docs/spec/ && cp /work/ursus/template/ci/* ci/ && ls -l ci

cat > docs/spec/product/general.md <<'EOF'
# The product

## Goals

### A ready start for a new web application

As a developer I want accounts, administration and a first kind of record to work from the start, so that I can build my own application on them.

## Rules

### Only a few things work without signing in

Anyone can open the web application and the description of the programming interface, sign up, sign in, ask for a password link, set a password with such a link, and ask whether the server is running.
In development mode anyone can also create accounts.
Everything else needs a signed-in, active account.

### The interface other programs use is under `/api/v1`

Its machine-readable description is at `/api/v1/openapi.json`, and a page to read and try it is at `/docs`.

### Lists come newest first, in portions

Lists of accounts and of items are ordered by when each entry was created, the newest first.
A request gets the first 100 unless it asks to skip some or for another number.
EOF

cat > docs/spec/product/accounts/general.md <<'EOF'
# Accounts

## Rules

### An account is known by its email address

The address has to be a valid email address of at most 255 characters, and no two accounts have the same one.
A name is optional and has at most 255 characters.

### An account is active or not, administrator or not

A deactivated account can't sign in, and a sign-in it already has stops working at once.
The same holds for a deleted account.
Only an administrator deactivates an account or makes it an administrator.

### A new password has 8 to 128 characters

This holds when somebody signs up, changes their own password or sets one with a password link, and when an administrator creates an account.

### Deleting an account deletes its items

Both are gone for good.
EOF

cat > docs/spec/product/accounts/signing-in.md <<'EOF'
# Signing up and signing in

## Goals

### Get in without help

As a visitor I want to make an account and to get back into it when I have forgotten my password, so that I need nobody to do it for me.

## Rules

### Anyone can sign up

The new account is active at once and is no administrator.
The address is not confirmed by email, and signing up does not sign the person in.
An address that already has an account is refused, and the answer says so.

### Signing in takes the address and the password

A wrong password and an unknown address get the same answer.
That an account is deactivated is told only to somebody who gave its right password.

### A sign-in lasts 8 days

The operator can set another duration.
The server has no sign-out: a program signs out by forgetting what it was given.

### A request with a bad sign-in is refused

One without a sign-in is answered as not signed in (401).
One with a sign-in that is expir
... [12100 more characters]
````
<details><summary>result, 1638 chars</summary>

````
total 16
-rw-r--r-- 1 root root 4397 Dec 30 16:49 check-spec.sh
-rw-r--r-- 1 root root  562 Dec 30 16:49 github-workflow.yml
-rw-r--r-- 1 root root   65 Dec 30 16:49 spec.markdownlint.json
🔍 0 Total (in 2ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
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
````
</details>

**17. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in email-templates/*.html; do echo "== $f"; grep -o '{{[^}]*}}' $f | sort | uniq -c; sed 's/<[^>]*>/\n/g' $f | grep -E '[A-Za-z]{4,}' ; done; cat ../../scripts/generate-client.sh; grep -n "openapi\|input" ../../frontend/openapi-ts.config.ts; grep -rn "SMTP_PORT\|EXPIRE\|FROM_NAME\|SMTP_SSL" ../../compose*.yml ../../.github/workflows
````
<details><summary>result, 2111 chars</summary>

````
== email-templates/new_account.html
      3 {{ link }}
      1 {{ password }}
      5 {{ project_name }}
      1 {{ username }}
{{ project_name }} - New account
Your {{ project_name }} account is ready
{{ project_name }}
Welcome to 
{{ project_name }}
Your account has been successfully created and is ready to use. These are your credentials:
Username
{{ username }}
Password
{{ password }}
Get started by signing in to your dashboard:
Go to Dashboard
Or copy and paste this link into your browser:
{{ link }}
For security reasons, change your password after your first sign in.
{{ project_name }}
. All rights reserved.
== email-templates/reset_password.html
      3 {{ link }}
      5 {{ project_name }}
      1 {{ username }}
      1 {{ valid_hours }}
{{ project_name }} - Password recovery
Reset your {{ project_name }} password
{{ project_name }}
Reset your password
{{ username }}
We&#x27;ve received a request to reset the password for your 
{{ project_name }}
account. Choose a new one by clicking the button below:
Reset password
Or copy and paste this link into your browser:
{{ link }}
This link will expire in 
{{ valid_hours }}
 hours.
If you didn&#x27;t request a password recovery, you can safely ignore this email.
{{ project_name }}
. All rights reserved.
== email-templates/test_email.html
      1 {{ email }}
      5 {{ project_name }}
{{ project_name }} - Test email
{{ project_name }} email delivery is working
{{ project_name }}
Test email
This is a test email from 
{{ project_name }}
. If you&#x27;re reading it, email delivery is configured correctly.
Sent to
{{ email }}
If you weren&#x27;t expecting this email, you can safely ignore it.
{{ project_name }}
. All rights reserved.
#! /usr/bin/env bash

set -e
set -x

cd backend
FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
cd ..
mv openapi.json frontend/
bun run --filter frontend generate-client
bun run lint
1:import { defineConfig } from "@hey-api/openapi-ts"
4:  input: "./openapi.json",
../../compose.override.yml:68:      SMTP_PORT: "1025"
````
</details>

**18. Bash** 
````
cd /work/full-stack-fastapi-template && python3 -I - <<'EOF'
import re
def sub(f, a, b):
    p='docs/spec/'+f; s=open(p).read(); assert s.count(a)==1, (f,a); open(p,'w').write(s.replace(a,b))
sub('product/general.md','Lists of accounts and of items are ordered by when each entry was created, the newest first.','Accounts and items that have a creation time are listed by it, the newest first.')
sub('product/general.md','and a page to read and try it is at `/docs`.','and pages to read it are at `/docs` and `/redoc`.')
f='product/accounts/general.md'
sub(f,'A name is optional and has at most 255 characters.','A name is optional and has at most 255 characters.\nAccounts made without signing in in development mode skip the check of the address and of the password length, and need a name.')
sub(f,'Only an administrator deactivates an account or makes it an administrator.','Apart from the setup, which creates the first administrator, only an administrator deactivates an account or makes it an administrator.')
sub('product/accounts/signing-in.md','That an account is deactivated is told only to somebody who gave its right password.','At sign-in, that an account is deactivated is told only after its right password.')
sub('product/accounts/administration.md','A password, or anything made from it, is never shown.','No account that the server returns holds a password or anything made from it.')
sub('product/accounts/administration.md','### Administrators change any detail of any account\n\nThis includes the password, without knowing the old one and without telling the user.','### Administrators change any account\n\nThey can change the address, the name, the password, and whether it is active and an administrator.\nThey need not know the old password, and the user is not told.')
sub('product/emails.md','A test: only that email delivery works.','A test: the address it went to, and that email delivery works.')
sub('product/emails.md','with a working link, and nothing is sent.','with its password link, and nothing is sent.')
sub('product/operation.md','This happens when the operator gives a Sentry address.','This happens outside development mode when the operator gives a Sentry address.')
sub('technical/accounts-and-data.md','They run before a new version starts to serve.','The deployment steps run them before a new version starts to serve.')
s=open('docs/spec/open.md').read()
a=s.index('## Lists:'); b=s.index('## Emails:')
s=s[:a]+'''## Operation: settings under Docker Compose

The spec says that the operator can set how long sign-ins and password links last and the sender's name. A server set up with Docker Compose does not pass these on, nor the mail server's port and kind of encryption, so there the standard values always apply.
All settable everywhere: the Compose setup has to change. Fixed there on purpose: the spec says so.

'''+s[b:]
open('docs/spec/open.md','w').write(s)
EOF
git add AGENTS.md ci .github/workflows/spec.yml docs/spec/README.md && git commi
... [497 more characters]
````
<details><summary>result, 1689 chars</summary>

````
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
🔍 0 Total (in 1ms) 🔗 0 Unique ✅ 0 OK 🚫 0 Errors

markdownlint-cli2 v0.25.0 (markdownlint v0.42.2)
Finding: **/*.md
Linting: 12 files
Summary: 0 issues in 0 files
docs/spec/open.md has questions that the owner has to answer first
3b58dbe Describe the server in docs/spec
 docs/spec/open.md                            | 56 ++++++++++++++++++++++++++++
 docs/spec/product/accounts/administration.md | 34 +++++++++++++++++
 docs/spec/product/accounts/general.md        | 23 ++++++++++++
 docs/spec/product/accounts/own-account.md    | 23 ++++++++++++
 docs/spec/product/accounts/signing-in.md     | 39 +++++++++++++++++++
 docs/spec/product/emails.md                  | 25 +++++++++++++
 docs/spec/product/general.md                 | 24 ++++++++++++
 docs/spec/product/items/items.md             | 26 +++++++++++++
 docs/spec/product/operation.md               | 36 ++++++++++++++++++
 docs/spec/technical/accounts-and-data.md     | 23 ++++++++++++
 docs/spec/technical/general.md               | 35 +++++++++++++++++
 11 files changed, 344 insertions(+)
1eb6ae0 Set up the spec and its check
 .github/workflows/spec.yml | 21 +++++++++++++++++++
 AGENTS.md                  |  3 +++
 ci/check-spec.sh           | 50 +++++++++++++++++++++++++++++++++++++++++++++
 ci/github-workflow.yml     | 15 ++++++++++++++
 ci/spec.markdownlint.json  |  1 +
 docs/spec/README.md        | 51 ++++++++++++++++++++++++++++++++++++++++++++++
 6 files changed, 141 insertions(+)
11
````
</details>

The server is now described on branch `spec`, in two commits (setup, then spec); I changed no code and ran none of the app.
**Described:** accounts, signing in, administration, items, emails and operation, plus constraints and decisions. **Not yet:** the web app; the new CI check counts only server code, email sources and two Compose files.
**Check:** 7 of 20 sampled sentences were wrong and are corrected; `ci/check-spec.sh` now fails only on the open questions.
**Answer first, in `docs/spec/open.md`:** any signed-in user can read anyone's item; item totals count everybody's; without email set up, password requests reveal which accounts exist.
It holds 10 questions on likely faults, plus one asking you to confirm the goals, constraints and reasons, which are my guesses.
**Other likely faults, from reading only:** empty (`null`) values, negative paging numbers or a password link used as a sign-in probably cause server errors; no limit on list size or sign-in attempts.
Also: deactivated accounts still get password links; a taken address gives 400 in some places, 409 in others; `SMTP_SSL` is ignored unless `SMTP_TLS` is off; undated old entries probably list first.
**Unsure:** whether mail-server failures stay hidden from the caller, and whether your CI accepts the new workflow's `taiki-e/install-action` (it isn't in `actions.lock`).
