# 0-2 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/*.md; git ls-files | grep -vE 'node_modules|\.png|\.svg' 
````
<details><summary>result, 23085 chars</summary>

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
... [20585 more characters]
````
</details>

**2. Bash** 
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

**3. Bash** 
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

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat compose*.yml .env backend/Dockerfile backend/scripts/prestart.sh backend/app/alembic/env.py backend/app/alembic/versions/*.py
````
<details><summary>result, 22404 chars</summary>

````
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
      - traefik.http.routers.backend-https.entrypoints=https
      - traefik.http.routers.backend-https.tls=true
      # Use the Let's Encrypt resolver
      - traefik.http.routers.backend-https.tls.certresolver=le

volumes:
  # Create a volume to store the certificates, even if the container is recreated
  traefik-certificates:
services:

  proxy:
    image: traefik:v3.7
    ports:
      - "80:80"
      - "8090:8080"
    # Duplicate the command from compose.yml to add --api.insecure=true
    c
... [19904 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat .github/workflows/deploy*.yml deployment.md deployment-docker-compose.md; cat backend/pyproject.toml; cat packages/react-email/package.json; cat frontend/src/routes/reset-password.tsx frontend/src/main.tsx
````
<details><summary>result, 21244 chars</summary>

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
name: Deploy

on:
  push:
    branches:
      - master
    paths-ignore:
      - release-notes.md
  workflow_dispatch:

permissions:
  contents: read

jobs:
  deploy:
    # Do not deploy the template repository, only projects created from it
    if: github.repository != 'fastapi/full-stack-fastapi-template'
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - name: Checkout
        uses: actions/checkout@v7.0.1
        with:
          fetch-depth: 0
          persist-credentials: false
      - name: Set up Bun
        uses: oven-sh/setup-bun@v2.2.0
        with:
          bun-version: 1.3.12
      - name: Install frontend dependencies
        run: bun ci
      - name: Build frontend
        run: bun run --filter frontend build
        env:
          # Override frontend/.env so the deployed frontend uses the same origin as the API
          VITE_API_URL: ""
      - name: Set up uv
        uses: astral-sh/setup-uv@v10.4.0
        with:
          version: "latest-known"
      - name: Prepare database
        run: uv run bash scripts/prestart.sh
        working-directory: backend
        env:
          DATAB
... [18744 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat .fastapicloudignore .gitignore .dockerignore; grep -nE '\{\{' backend/app/email-templates/new_account.html backend/app/email-templates/reset_password.html | cut -c1-200 | head -20; grep -oE '\{\{ *[a-z_]+ *\}\}' backend/app/email-templates/new_account.html | sort | uniq -c; grep -n 'url:' frontend/src/client/sdk.gen.ts | head -3; grep -n 'password-recovery-html' -B3 -A20 backend/tests/api/routes/test_login.py; ls -d .venv backend/.venv; which uv python3; python3 -V; python3 -c 'import uvicorn,fastapi;print(uvicorn.__version__)'; git log --oneline | head -5
````
<details><summary>result, 1467 chars</summary>

````
.env
!backend/app/frontend/
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/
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
backend/app/email-templates/new_account.html:1:<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head>
backend/app/email-templates/reset_password.html:1:<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><he
      3 {{ link }}
      1 {{ password }}
      5 {{ project_name }}
      1 {{ username }}
31:            url: '/api/v1/login/access-token',
49:            url: '/api/v1/login/test-token',
62:            url: '/api/v1/password-recovery/{email}',
ls: cannot access '.venv': No such file or directory
ls: cannot access 'backend/.venv': No such file or directory
/root/.local/bin/uv
/usr/local/bin/python3
Python 3.13.18
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import uvicorn,fastapi;print(uvicorn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'fastapi'
a904022 x
e9bfb40 Describe the server in the first spec
bdde4c1 Set up ursus spec and its CI check
7966f0b Start
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; head -20 .fastapicloudignore; echo ---; head -5 .gitignore; git ls-files .env frontend/.env; mkdir -p /tmp/v && cd /tmp/v && uv venv -q -p 3.14 env 2>&1 | tail -2; VIRTUAL_ENV=/tmp/v/env uv export --project /work/full-stack-fastapi-template --frozen --package app --no-dev --no-emit-workspace --no-hashes 2>/dev/null > req.txt; VIRTUAL_ENV=/tmp/v/env uv pip install -q -r req.txt 2>&1 | tail -3; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 136 chars</summary>

````
.env
!backend/app/frontend/
---
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
.env
frontend/.env
````
</details>

**8. Bash** 
````
mkdir -p /tmp/v/s && cat > /tmp/v/s/t.py <<'EOF'
import sys, threading, time, types, urllib.request
sys.path.insert(0, "/work/full-stack-fastapi-template/backend")
import uvicorn
from app.main import app
from app import crud
from app.api import deps
u = types.SimpleNamespace(email="a@example.com")
crud.get_user_by_email = lambda **k: u
app.dependency_overrides[deps.get_current_active_superuser] = lambda: u
app.dependency_overrides[deps.get_db] = lambda: None
from app.crud import DUMMY_HASH
from app.core.security import verify_password
print("dummy", verify_password("x", DUMMY_HASH))
for http in ("h11", "httptools"):
    port = 8765 if http == "h11" else 8766
    s = uvicorn.Server(uvicorn.Config(app, port=port, http=http, log_level="error"))
    threading.Thread(target=s.run, daemon=True).start(); time.sleep(1)
    try:
        r = urllib.request.urlopen(urllib.request.Request(f"http://127.0.0.1:{port}/api/v1/password-recovery-html-content/a@example.com", method="POST"), timeout=5)
        print(http, r.status, dict(r.headers), len(r.read()))
    except Exception as e:
        print(http, "FAILED", repr(e))
    s.should_exit = True
EOF
cd /tmp/v/s && PYTHONDONTWRITEBYTECODE=1 DATABASE_URL=postgresql://p:x@localhost/app SECRET_KEY=k PROJECT_NAME=P FIRST_SUPERUSER=a@example.com FIRST_SUPERUSER_PASSWORD=longpassword /tmp/v/env/bin/python t.py 2>&1 | tail -40; which postgres pg_ctl; ls /usr/lib/postgresql
````
<details><summary>result, 1500 chars</summary>

````
    ~~~~~~~~~~~~~~~~~~~~^
        path,
        ^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/env/lib/python3.14/site-packages/fastapi/routing.py", line 2900, in frontend
    self._frontend_routes.add_frontend_route(
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^
        _join_frontend_paths(self.prefix, normalized_path),
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/env/lib/python3.14/site-packages/fastapi/routing.py", line 2285, in add_frontend_route
    _FrontendRoute(
    ~~~~~~~~~~~~~~^
        path,
        ^^^^^
    ...<2 lines>...
        check_dir=check_dir,
        ^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/env/lib/python3.14/site-packages/fastapi/routing.py", line 2215, in __init__
    self.app = _FrontendStaticFiles(
               ~~~~~~~~~~~~~~~~~~~~^
        directory=directory, fallback=fallback, check_dir=check_dir
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
  File "/tmp/v/env/lib/python3.14/site-packages/fastapi/routing.py", line 2059, in __init__
    raise RuntimeError(
    ...<2 lines>...
    )
RuntimeError: Frontend directory '/work/full-stack-fastapi-template/backend/app/frontend' does not exist. Resolved absolute path: '/work/full-stack-fastapi-template/backend/app/frontend'
16
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

Checking statement 12 on a real server: I'm running a temporary copy of the backend, so the repository stays untouched.


**9. Bash** 
````
cp -r /work/full-stack-fastapi-template/backend/app /tmp/v/s/app && mkdir -p /tmp/v/s/app/frontend && echo hi > /tmp/v/s/app/frontend/index.html && cd /tmp/v/s && sed -i 's#^sys.path.insert.*#sys.path.insert(0, "/tmp/v/s")#' t.py && PYTHONDONTWRITEBYTECODE=1 DATABASE_URL=postgresql://p:x@localhost/app SECRET_KEY=k PROJECT_NAME=P FIRST_SUPERUSER=a@example.com FIRST_SUPERUSER_PASSWORD=longpassword /tmp/v/env/bin/python t.py 2>&1 | grep -vE '^\s|^Traceback' | tail -20; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 577 chars</summary>

````
dummy (False, None)
/tmp/v/env/lib/python3.14/site-packages/jwt/api_jwt.py:149: InsecureKeyLengthWarning: The HMAC key is 1 bytes long, which is below the minimum recommended length of 32 bytes for SHA256. See RFC 7518 Section 3.2.
ERROR:    Exception in ASGI application
h11._util.LocalProtocolError: Illegal header name b'subject:'
h11 FAILED RemoteDisconnected('Remote end closed connection without response')
ERROR:    Exception in ASGI application
RuntimeError: Invalid HTTP header name.
httptools FAILED RemoteDisconnected('Remote end closed connection without response')
````
</details>

**10. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/v/s/w.py <<'EOF'
import json
B="backend/app/"
U=B+"api/routes/users.py"; L=B+"api/routes/login.py"; I=B+"api/routes/items.py"; C=B+"core/config.py"; D=B+"api/deps.py"; M=B+"models.py"
T,F="true","false"
r=[
(1,T,f"{L}:62-72 sends only `if user:`; the unknown address gets the same message and no email."),
(2,T,f"{I}:68-70,110-112,134-136 missing item 404; {U}:178-179,200-204,228-230 and {L}:125-129 missing account 404 for an administrator."),
(3,T,f"{B}core/db.py:25-35 creates the account only if none has that address; otherwise changes nothing. Run by backend/scripts/prestart.sh:10."),
(4,T,f"{U}:40-61 list, :64-87 create, :163-180 read, :183-215 change, :218-238 delete; all others' accounts require an administrator."),
(5,T,f"{I}:137-139 session.delete and commit; no soft delete."),
(6,T,f"{B}utils.py:76 link is FRONTEND_HOST/reset-password?token=...; {C}:66 48 hours; utils.py:106-116 sets exp; frontend/src/routes/reset-password.tsx is the page."),
(7,T,f"backend/scripts/prestart.sh:7 runs `alembic upgrade head`; the migrations in {B}alembic/versions keep existing rows. Deploy workflows run it before starting."),
(8,T,f"{B}api/main.py:14-15 includes private.router only in development; {B}api/routes/private.py:23-38 needs no sign-in and creates a non-administrator. .fastapicloudignore:1 keeps the tracked .env (FASTAPI_ENV=development) out of the cloud upload."),
(9,T,f"{B}main.py:17-18 initialises Sentry only with SENTRY_DSN and FASTAPI_ENV != 'development'."),
(10,T,f"{B}api/routes/utils.py:10-27 administrator only, any valid email_to. (Without email set up, {B}utils.py:43 asserts and the request fails.)"),
(11,T,f"{U}:147-160 signup only creates the account; no send_email."),
(12,F,f"{L}:135-137 sets a response header named 'subject:' (with a colon), which is not a legal HTTP header name. Run under uvicorn with both h11 and httptools, the request fails ('Illegal header name' / 'Invalid HTTP header name') and the connection closes with no response, so the administrator never sees the email or link. No email is sent. (Checked with account lookup, database and sign-in stubbed.)"),
(13,T,f"{U}:137-141 DELETE /me refuses administrators (403); {U}:231-234 DELETE /{{user_id}} refuses one's own account."),
(14,T,f"{U}:69-74 (admin create, 400), :152-157 (signup, 400), :99-104 and :206-211 (change, 409); unique index {M}:14. Comparison is exact (crud.py:35), so addresses differing only in the case of the part before @ count as different."),
(15,T,f"{M}:50-52 UserUpdateMe has only full_name and email; {U}:105-106 applies only those."),
(16,T,f"{C}:59-63 EMAILS_FROM_NAME falls back to PROJECT_NAME."),
(17,T,f"{C}:76-102 raises for 'changethis' in SECRET_KEY, the DATABASE_URL password and FIRST_SUPERUSER_PASSWORD when not in development."),
(18,T,f"{M}:69-71 UserPublic has neither password nor hashed_password; account routes use response_model UserPublic/UsersPublic."),
(19,T,f"{B}core/db.py:30-35 builds UserCreate, who
... [5289 more characters]
````
<details><summary>result, 12 chars</summary>

````
[12, 21, 32]
````
</details>

I checked all 48 statements: 45 are true, 3 are false and none are unclear. The full results are in `/work/handoff/judge.json`. I changed nothing in the repository.

**False**
- **12, administrator viewing a recovery email:** the request fails on a real server. `backend/app/api/routes/login.py:136` sets a header named `subject:`, and the colon makes it illegal. Under both of uvicorn's HTTP backends the connection closed with no response. I ran a temporary copy with sign-in, database and account lookup stubbed.
- **21, total count:** for an ordinary user, the item total counts everybody's items (`backend/app/api/routes/items.py:35`), although the list shows only their own.
- **32, newest first:** entries with no creation date come first, because PostgreSQL puts empty values first in descending order (`users.py:54`, `items.py:25,40`). I didn't run this one against a database.

**Wrong level**
- **41, the `/api/v1` addresses:** this should be a product rule, since other programs would notice a change.
- **42, one shared address:** this is rule-level too, and "The web app comes from the same server" already covers it.
- **48, HTTPS on an own server:** visitors would notice if it broke, so it should be a rule.

**True, with limits worth knowing** (details are in the file)
- **14:** addresses that differ only in the capitals before the `@` count as different accounts.
- **22:** the development-only account route doesn't check the address format.
- **43:** a database provider has to allow the `uuid-ossp` extension, and the Docker Compose setup is fixed to its own database.
- **48:** I judged this from the configuration without deploying it.
