# 0-2 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md docs/spec/product/*.md docs/spec/technical/general.md; git ls-files backend/app packages/react-email compose*.yml .env* .gitignore frontend/src deploy* | grep -v -E 'components/ui|\.svg|\.png'
````
<details><summary>result, 18547 chars</summary>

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
... [16047 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/deps.py api/main.py api/routes/*.py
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

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat core/*.py crud.py models.py utils.py main.py initial_data.py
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

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env .gitignore compose.yml compose.deploy.yml; cat backend/Dockerfile Dockerfile backend/scripts/prestart.sh backend/pyproject.toml packages/react-email/package.json; git ls-files | grep -E 'workflows|Dockerfile|scripts|\.env|deploy'
````
<details><summary>result, 11381 chars</summary>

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
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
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
      FIRST_SUPERUSER_PASSWORD: ${FIRST_SUPERUSER_PASSWORD:?V
... [8881 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/*.tsx packages/react-email/ui/Layout.tsx backend/app/email-templates/*.html | cut -c1-600; cat frontend/src/main.tsx; git log --oneline -15 -- backend/app/email-templates packages/react-email
````
<details><summary>result, 9164 chars</summary>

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
... [6664 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat compose.override.yml .github/workflows/deploy*.yml; cat deployment-docker-compose.md | grep -n -i -E 'prestart|initial|compose |EMAILS_FROM|SMTP|secret|\.env|https'; grep -n -i -E 'prestart|FASTAPI_ENV|\.env|secret|EMAILS_FROM_NAME|frontend' deployment.md; ls -a . backend; cat .fastapicloudignore .dockerignore
````
<details><summary>result, 10741 chars</summary>

````
services:

  proxy:
    image: traefik:v3.7
    ports:
      - "80:80"
      - "8090:8080"
    # Duplicate the command from compose.yml to add --api.insecure=true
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
      # Enable debug logging for local development
      - --log.level=DEBUG
      # Enable the Dashboard and API
      - --api
      # Enable the Dashboard and API in insecure mode for local development
      - --api.insecure=true
  db:
    ports:
      - "5432:5432"

  adminer:
    ports:
      - "8080:8080"

  backend:
    ports:
      - "8000:8000"
    build:
      context: .
      dockerfile: backend/Dockerfile
    # command: sleep infinity  # Infinite loop to keep container alive doing nothing
    command:
      - fastapi
      - dev
      - --host
      - "0.0.0.0"
    develop:
      watch:
        - path: ./backend
          action: sync
          target: /app/backend
          ignore:
            - .venv
        - path: ./backend/pyproject.toml
          action: rebuild
        - path: ./frontend
          action: rebuild
          ignore:
            - ./frontend/node_modules
            - ./frontend/dist
            - ./frontend/blob-report
            - ./frontend/test-results
    # TODO: remove once coverage is done locally
    volumes:
      - ./backend/htmlcov:/app/backend/htmlcov
    environment:
      FASTAPI_ENV: "development"
      SMTP_HOST: "mailpit"
      SMTP_PORT: "1025"
      SMTP_TLS: "false"

  mailpit:
    image: axllent/mailpit
    ports:
      - "8025:8025"
      - "1025:1025"

  playwright:
    build:
      context: .
      dockerfile: frontend/Dockerfile.playwright
      args:
        - NODE_ENV=production
    ipc: host
    depends_on:
      - backend
      - mailpit
    environment:
      - FIRST_SUPERUSER=${FIRST_SUPERUSER:?Variable not set}
      - FIRST_SUPERUSER_PASSWORD=${FIRST_SUPERUSER_PASSWORD:?Variable not set}
      - PLAYWRIGHT_BASE_URL=http://backend:8000
      - VITE_API_URL=http://backend:8000
      - MAILPIT_HOST=http://mailpit:8025
      # For the reports when run locall
... [8241 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat alembic/versions/*.py; for f in email-templates/*.html; do echo "== $f"; grep -o '{{[^}]*}}' $f | sort | uniq -c; sed 's/<[^>]*>/ /g' $f | tr -s ' '; echo; done
````
<details><summary>result, 13853 chars</summary>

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
... [11353 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; ls -d .venv backend/.venv node_modules packages/react-email/node_modules 2>/dev/null; which python3 uv bun; python3 -V; grep -A2 -E '^name = "(uvicorn|bcrypt|pwdlib|emails|httptools|fastapi)"$' uv.lock; pip list 2>/dev/null | grep -i -E 'uvicorn|bcrypt|pwdlib|emails|httptools|fastapi'
````
<details><summary>result, 636 chars</summary>

````
/usr/local/bin/python3
/root/.local/bin/uv
/root/.bun/bin/bun
Python 3.13.18
name = "bcrypt"
version = "5.0.0"
source = { registry = "https://pypi.org/simple" }
--
name = "emails"
version = "1.1.3"
source = { registry = "https://pypi.org/simple" }
--
name = "fastapi"
version = "0.165.0"
source = { registry = "https://pypi.org/simple" }
--
name = "httptools"
version = "0.8.0"
source = { registry = "https://pypi.org/simple" }
--
name = "pwdlib"
version = "0.4.2"
source = { registry = "https://pypi.org/simple" }
--
name = "uvicorn"
version = "0.49.0"
source = { registry = "https://pypi.org/simple" }
uvicorn                   0.54.0
````
</details>

**9. Bash** 
````
mkdir -p /tmp/v && cd /work/full-stack-fastapi-template && UV_PROJECT_ENVIRONMENT=/tmp/v/venv uv sync --frozen --package app --no-install-workspace 2>&1 | tail -5; git status --short
````
<details><summary>result, 95 chars</summary>

````
 + uvicorn==0.49.0
 + uvloop==0.22.1
 + watchfiles==1.2.0
 + websockets==16.0
 + zizmor==1.33.1
````
</details>

**10. Bash** 
````
mkdir -p /tmp/v/scripts && cd /tmp/v/scripts && cat > t.py <<'EOF'
import os, sys, threading, time, types
os.environ.update(SECRET_KEY="x"*40, PROJECT_NAME="P", DATABASE_URL="postgresql://u:p@localhost:1/db",
  FIRST_SUPERUSER="a@example.com", FIRST_SUPERUSER_PASSWORD="y"*20, SMTP_HOST="localhost", EMAILS_FROM_EMAIL="i@example.com", SMTP_PORT="1")
sys.path.insert(0,"/work/full-stack-fastapi-template/backend")
import uvicorn, httpx
from app.main import app
from app import crud
from app.api import deps
from app.core import security
app.dependency_overrides[deps.get_current_active_superuser]=lambda: None
app.dependency_overrides[deps.get_db]=lambda: None
crud.get_user_by_email=lambda **k: types.SimpleNamespace(email=k["email"]) if k["email"].startswith("known") else None
for http in ("httptools","h11"):
    port=8765 if http=="h11" else 8766
    s=uvicorn.Server(uvicorn.Config(app,port=port,http=http,log_level="critical"))
    threading.Thread(target=s.run,daemon=True).start(); time.sleep(1)
    try:
        r=httpx.post(f"http://127.0.0.1:{port}/api/v1/password-recovery-html-content/known@example.com"); print(http,r.status_code,len(r.text),dict(r.headers).keys())
    except Exception as e: print(http,"ERR",repr(e))
    for m in ("known@example.com","nobody@example.com","notanemail"):
        r=httpx.post(f"http://127.0.0.1:{port}/api/v1/password-recovery/{m}",timeout=20); print(m,r.status_code,r.text)
    s.should_exit=True
try:
    from passlib.context import CryptContext
except ImportError: pass
import bcrypt
h=bcrypt.hashpw(b"a"*72,bcrypt.gensalt(4)).decode()
try: print("bcrypt long", security.verify_password("a"*100,h)[0])
except Exception as e: print("bcrypt long ERR",repr(e))
EOF
PYTHONDONTWRITEBYTECODE=1 /tmp/v/venv/bin/python t.py 2>&1 | grep -v Traceback | head -60
````

**11. Bash** 
````
cp -r /work/full-stack-fastapi-template/packages/react-email /tmp/v/re && cd /tmp/v/re && rm -rf node_modules && bun install 2>&1 | tail -3 && bunx email export --outDir /tmp/v/out 2>&1 | tail -5; for f in new_account reset_password test_email; do echo "== $f"; diff <(sed 's/></>\n</g' /tmp/v/out/$f.html) <(sed 's/></>\n</g' /work/full-stack-fastapi-template/backend/app/email-templates/$f.html) | head -10; done
````
<details><summary>result, 1881 chars</summary>

````
  File "/tmp/v/scripts/t.py", line 6, in <module>
    from app.main import app
  File "/work/full-stack-fastapi-template/backend/app/main.py", line 36, in <module>
    app.frontend("/", directory=FRONTEND_DIR)
    ~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/v/venv/lib/python3.14/site-packages/fastapi/applications.py", line 1392, in frontend
    self.router.frontend(
    ~~~~~~~~~~~~~~~~~~~~^
        path,
        ^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/venv/lib/python3.14/site-packages/fastapi/routing.py", line 2900, in frontend
    self._frontend_routes.add_frontend_route(
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        _join_frontend_paths(self.prefix, normalized_path),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/venv/lib/python3.14/site-packages/fastapi/routing.py", line 2285, in add_frontend_route
    _FrontendRoute(
    ~~~~~~~~~~~~~~^
        path,
        ^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/venv/lib/python3.14/site-packages/fastapi/routing.py", line 2215, in __init__
    self.app = _FrontendStaticFiles(
               ~~~~~~~~~~~~~~~~~~~~^
        directory=directory, fallback=fallback, check_dir=check_dir
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/venv/lib/python3.14/site-packages/fastapi/routing.py", line 2059, in __init__
    raise RuntimeError(
    ...<2 lines>...
    )
RuntimeError: Frontend directory '/work/full-stack-fastapi-template/backend/app/frontend' does not exist. Resolved absolute path: '/work/full-stack-fastapi-template/backend/app/frontend'
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>
<details><summary>result, 267 chars</summary>

````
+ react-email@6.11.16

159 packages installed [6.75s]
out
├── new_account.html
├── reset_password.html
└── test_email.html
[32m√[39m Successfully exported emails
== new_account
== reset_password
== test_email
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

The email export matches the committed files exactly. Next I'm running a copy of the backend on a real server to check a few behaviours that reading alone doesn't settle.


**12. Bash** 
````
cp -r /work/full-stack-fastapi-template/backend /tmp/v/be && mkdir -p /tmp/v/be/app/frontend && echo x > /tmp/v/be/app/frontend/index.html && cd /tmp/v/scripts && sed -i 's#/work/full-stack-fastapi-template/backend#/tmp/v/be#' t.py && PYTHONDONTWRITEBYTECODE=1 timeout 150 /tmp/v/venv/bin/python t.py 2>&1 | grep -E '^(h11|httptools|known|nobody|notanemail|bcrypt)|RuntimeError|LocalProtocolError|Illegal|Invalid HTTP' | head -40; git -C /work/full-stack-fastapi-template status --short
````
<details><summary>result, 867 chars</summary>

````
httptools ERR RemoteProtocolError('Server disconnected without sending a response.')
known@example.com 200 {"message":"If that email is registered, we sent a password recovery link"}
nobody@example.com 200 {"message":"If that email is registered, we sent a password recovery link"}
notanemail 200 {"message":"If that email is registered, we sent a password recovery link"}
h11 ERR RemoteProtocolError('Server disconnected without sending a response.')
known@example.com 200 {"message":"If that email is registered, we sent a password recovery link"}
nobody@example.com 200 {"message":"If that email is registered, we sent a password recovery link"}
notanemail 200 {"message":"If that email is registered, we sent a password recovery link"}
bcrypt long ERR HashVerificationError('Password verification failed.')
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**13. Bash** 
````
cd /tmp/v/scripts && sed -i 's/log_level="critical"/log_level="error"/' t.py && PYTHONDONTWRITEBYTECODE=1 timeout 150 /tmp/v/venv/bin/python t.py 2>&1 | grep -E '(Error|Invalid|Illegal)' | sort | uniq -c | head; grep -n "HEADER_RE" /tmp/v/venv/lib/python3.14/site-packages/uvicorn/protocols/http/httptools_impl.py; grep -rn "password-recovery-html-content" /work/full-stack-fastapi-template/backend/tests /work/full-stack-fastapi-template/frontend/src | head; grep -rn EMAILS_FROM_NAME /work/full-stack-fastapi-template --include=*.yml --include=*.md --include=.env
````
<details><summary>result, 1268 chars</summary>

````
      1     raise LocalProtocolError(msg)
      1     raise RuntimeError("Invalid HTTP header name.")  # pragma: full coverage
      1     validate(_field_name_re, name, "Illegal header name {!r}", name)
      1 RuntimeError: Invalid HTTP header name.
      1 bcrypt long ERR HashVerificationError('Password verification failed.')
      1 h11 ERR RemoteProtocolError('Server disconnected without sending a response.')
      1 h11._util.LocalProtocolError: Illegal header name b'subject:'
      1 httptools ERR RemoteProtocolError('Server disconnected without sending a response.')
30:HEADER_RE = re.compile(b'[\x00-\x1f\x7f()<>@,;:\\[\\]={} \t\\\\"]')
497:                if HEADER_RE.search(name):
/work/full-stack-fastapi-template/frontend/src/client/sdk.gen.ts:93:            url: '/api/v1/password-recovery-html-content/{email}',
/work/full-stack-fastapi-template/frontend/src/client/types.gen.ts:450:    url: '/api/v1/password-recovery-html-content/{email}';
/work/full-stack-fastapi-template/release-notes.md:313:* 🐛 Fix `EMAILS_FROM_NAME` type to be `str` instead of `EmailStr`. PR [#1940](https://github.com/fastapi/full-stack-fastapi-template/pull/1940) by [@martin0258](https://github.com/martin0258).
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**14. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/v/scripts/w.py <<'EOF'
import json
A="backend/app/"
M,U,L,I,C,T=A+"models.py",A+"api/routes/users.py",A+"api/routes/login.py",A+"api/routes/items.py",A+"core/config.py",A+"utils.py"
E={
1:("true",f"{M}:14-24 UserCreate: password 8-128, is_active True, is_superuser False; used by {U}:56-69."),
2:("true",f"{C}:76-79 emails_enabled needs both SMTP_HOST and EMAILS_FROM_EMAIL; {T}:39 send_email asserts it."),
3:("true",f"{T}:63, :73, :94: all three subjects start with PROJECT_NAME."),
4:("true",f"{T}:66 passes email_to; {A}email-templates/test_email.html shows 'Sent to {{{{ email }}}}'."),
5:("true",f"{M}:14-18: is_superuser is a boolean, default False; the column is not nullable (alembic e2412789c190)."),
6:("true",f"{A}core/db.py:24-34 creates the user only if none has that email."),
7:("true",f"Login ({L}:24), signup ({U}:146), password-recovery ({L}:54), reset-password ({L}:78) and health-check ({A}api/routes/utils.py:29) need no token; other routes do. private.py is dev-only ({A}api/main.py:13) and covered by the next sentence of the entry."),
8:("true",f"{I}:13-15: skip and limit, limit defaults to 100, applied in both branches."),
9:("true",f"{I}:83-84 model_dump(exclude_unset=True) changes only the fields that were sent."),
10:("true",f"Tokens are stateless JWTs ({A}core/security.py:23-27, {A}api/deps.py:30-45); there is no logout or revocation route."),
11:("true",f"{L}:59-75 same message either way. Checked on a running server with an unreachable mail server: known and unknown address both got 200 with the same body."),
12:("true",f"{A}main.py:15-16: Sentry starts only if SENTRY_DSN is set and FASTAPI_ENV is not development."),
13:("false",f"The default and override exist in the code ({C}:68-72), but compose.yml:54-70 does not pass EMAILS_FROM_NAME to the backend, and the image holds no .env (backend/Dockerfile). On an own server with Docker Compose, a configured sender name is ignored and the project's name is used. It works where the variable reaches the process (FastAPI Cloud, local run)."),
14:("true",f"{M}:131-133 NewPassword.new_password 8-128; used by {L}:78."),
15:("true",f"{U}:135-138 refuses DELETE /me for a superuser; {U}:221-224 also refuses deleting oneself by id."),
16:("true",f"{U}:61-66 (create, 400) and {U}:196-201 (change, 409) refuse another account's email."),
17:("true",f"{U}:69-77 and {T}:92-103 put the password, unencrypted and unmasked, into new_account.html. It is not HTML-escaped ({T}:30-31), so markup-like characters can display wrongly."),
18:("false",f"{M}:45 UserUpdate.password has no min_length, so PATCH /users/{{id}} ({U}:175-204) accepts a password shorter than 8. {L}:54-55 takes email as plain str: POST /password-recovery/notanemail returned 200 on a running server, not 422. The dev-only {A}api/routes/private.py:16-20 also checks no limits or email format."),
19:("false",f"{I}:45-53 read_item has no owner or superuser check: any signed-in user can read any item by id, tho
... [5015 more characters]
````
<details><summary>result, 33 chars</summary>

````
Counter({'true': 42, 'false': 6})
````
</details>

I checked all 48 statements: 42 are true, 6 are false, none unclear. The results are in `/work/handoff/judge.json`, and the repository is unchanged.

**False**

| # | Statement | What the code does |
|---|---|---|
| 24 | A superuser can see any account's recovery email | **The request fails.** `backend/app/api/routes/login.py:128` sets a header named `subject:`, and the colon is illegal. On a real server the connection dropped with no response. |
| 19 | Superuser-only actions are refused to everyone else | `read_item` (`backend/app/api/routes/items.py:45-53`) has no permission check, so **any signed-in user can read any item** if they have its ID. |
| 18 | Input that breaks a limit gets 422 | A superuser can change a password to fewer than 8 characters (`backend/app/models.py:45`). Password recovery also accepts `notanemail` with a 200. |
| 44 | Nobody has to set a new password because the method changed | An old bcrypt account with a password over 72 bytes raises an error on sign-in. |
| 23 | Unknown email and wrong password get the same answer | For an old bcrypt account, a wrong password over 72 bytes would give a 500 instead of a 400. |
| 13 | The sender's name can be configured | `compose.yml` doesn't pass `EMAILS_FROM_NAME` to the server, so on your own server the setting is ignored. |

23 and 13 are narrow cases, so you could reasonably count them as true.

**Level:** only 42 is on the wrong one. "Browsers are sent to HTTPS" is something a user notices, so it's a rule and should be split from the Docker Compose constraint.

**Also noticed, outside these statements:** an ordinary user's item list reports the count of *everyone's* items (`items.py:30-31`).

**How far the checks went**
- **Recovery email (24):** I ran it on a real server with the superuser check and account lookup stubbed out.
- **bcrypt (23, 44):** I reproduced the error in the password check itself, not through the sign-in route. I didn't use a database.
- **Email templates (46):** re-exporting a copy produced files identical to the committed ones.
