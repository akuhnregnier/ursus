# 0-2 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; git ls-files backend/app frontend/src | grep -v components/ui; ls . backend /work/handoff
````
<details><summary>result, 9863 chars</summary>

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
... [7363 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec; for f in product/*.md technical/*.md; do echo "=== $f"; cat $f; done
````
<details><summary>result, 9141 chars</summary>

````
=== product/accounts.md
# Accounts

## Goals

As a visitor I want to make my own account, so that I can use the product without waiting for anyone.

As an administrator I want to manage everybody's accounts, so that I decide who can use the product.

## Rules

### Anyone can sign up

Signing up needs an email address and a password; a name is optional.
The new account is an active, ordinary user at once, without confirming the address.
Sign-up can't make an administrator.

### An email address belongs to one account only

Signing up, creating an account or changing an address to one that another account has is refused.

### Names and addresses have at most 255 characters

The address has to have the form of an email address.

### Users see and change their own account

They can read it, change their name and email address, and change their password.
A new address counts at once, without confirming it.
They can't change whether their account is active or an administrator.

### Users can delete their own account

The account and all its items are removed for good.
An administrator can't delete their own account.

### Administrators manage all accounts

They can list, read, create, change and delete accounts.
They can set another account's password, make it an administrator and deactivate it.
Deleting an account removes its items too.

### A user can't look at other accounts

Asking for another account is refused in the same way whether it exists or not.

### Account details never include the password

What the server tells about an account holds neither the password nor its stored form.
=== product/emails.md
# Emails

## Goals

As a user I want to get by email what I need to get into my account, so that nobody has to hand it to me.

## Rules

### Email is optional

It is set up when the server has a mail server and a sender address.
By default the sender name is the project's name.

### A new account made by an administrator gets a welcome email

It goes out if email is set up, and holds the address, the password and a link to the web app.
People who sign up themselves get no email.

### An administrator can send a test email

It goes to any address the administrator names.

### An administrator can look at an account's recovery email

The answer is meant to show the email, with a working recovery link, instead of sending it.
=== product/general.md
# The server as a whole

This spec covers the server: what the web app and other programs can ask of it.
The sc
... [6641 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in api/deps.py api/main.py api/routes/*.py core/*.py crud.py main.py models.py utils.py initial_data.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2227 chars</summary>

````
<persisted-output>
Output too large (41.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/07a19fdf-ac62-41fe-885b-d065700aa718/tool-results/bubfmyhkb.txt

Preview (first 2KB):
=== api/deps.py
     1	from collections.abc import Generator
     2	from typing import Annotated
     3	
     4	import jwt
     5	from fastapi import Depends, HTTPException, status
     6	from fastapi.security import OAuth2PasswordBearer
     7	from jwt.exceptions import InvalidTokenError
     8	from pydantic import ValidationError
     9	from sqlmodel import Session
    10	
    11	from app.core import security
    12	from app.core.config import settings
    13	from app.core.db import engine
    14	from app.models import TokenPayload, User
    15	
    16	reusable_oauth2 = OAuth2PasswordBearer(
    17	    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
    18	)
    19	
    20	
    21	def get_db() -> Generator[Session]:
    22	    with Session(engine) as session:
    23	        yield session
    24	
    25	
    26	SessionDep = Annotated[Session, Depends(get_db)]
    27	TokenDep = Annotated[str, Depends(reusable_oauth2)]
    28	
    29	
    30	def get_current_user(session: SessionDep, token: TokenDep) -> User:
    31	    try:
    32	        payload = jwt.decode(
    33	            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
    34	        )
    35	        token_data = TokenPayload(**payload)
    36	    except InvalidTokenError, ValidationError:
    37	        raise HTTPException(
    38	            status_code=status.HTTP_403_FORBIDDEN,
    39	            detail="Could not validate credentials",
    40	        )
    41	    user = session.get(User, token_data.sub)
    42	    if not user:
    43	        raise HTTPException(status_code=404, detail="User not found")
    44	    if not user.is_active:
    45	        raise HTTPException(status_code=400, detail="Inactive user")
    46	    return user
    47	
    48	
    49	CurrentUser = Annotated[User, Depends(get_current_user)]
    50	
    51	
    52	def get_current_active_superuser(current_user: CurrentUser) -> User:
    53	    if not current_user.is_superuser:
    54	        raise HTTPException(
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n backend/Dockerfile compose.yml compose.override.yml; cat -n backend/scripts/prestart.sh backend/pyproject.toml; cat -n frontend/openapi-ts.config.ts frontend/src/main.tsx frontend/src/hooks/useAuth.ts; ls scripts frontend packages/*; cat scripts/generate*client*
````
<details><summary>result, 17447 chars</summary>

````
     1	FROM oven/bun:1 AS frontend-build
     2	
     3	WORKDIR /app
     4	
     5	COPY package.json bun.lock /app/
     6	COPY frontend/package.json /app/frontend/
     7	
     8	WORKDIR /app/frontend
     9	
    10	RUN bun install
    11	
    12	COPY ./frontend /app/frontend
    13	
    14	ARG VITE_API_URL=
    15	
    16	RUN bun run build
    17	
    18	
    19	FROM python:3.14
    20	
    21	ENV PYTHONUNBUFFERED=1
    22	
    23	# Install uv
    24	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
    25	COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/
    26	
    27	# Compile bytecode
    28	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#compiling-bytecode
    29	ENV UV_COMPILE_BYTECODE=1
    30	
    31	# uv Cache
    32	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#caching
    33	ENV UV_LINK_MODE=copy
    34	
    35	WORKDIR /app/
    36	
    37	# Place executables in the environment at the front of the path
    38	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#using-the-environment
    39	ENV PATH="/app/.venv/bin:$PATH"
    40	
    41	# Install dependencies
    42	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
    43	RUN --mount=type=cache,target=/root/.cache/uv \
    44	    --mount=type=bind,source=uv.lock,target=uv.lock \
    45	    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    46	    uv sync --frozen --no-install-workspace --package app
    47	
    48	COPY ./backend/scripts /app/backend/scripts
    49	
    50	COPY ./backend/pyproject.toml ./backend/alembic.ini /app/backend/
    51	
    52	COPY ./backend/app /app/backend/app
    53	
    54	COPY --from=frontend-build /app/backend/app/frontend /app/backend/app/frontend
    55	
    56	# Sync the project
    57	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
    58	RUN --mount=type=cache,target=/root/.cache/uv \
    59	    --mount=type=bind,source=uv.lock,target=uv.lock \
    60	    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    61	    uv sync --frozen --package app
    62	
    63	WORKDIR /app/backend/
    64	
    65	CMD ["fastapi", "run", "--workers", "4"]
    66	services:
    67	
    68	  proxy:
    69	    image: traefik:v3.7
    70	    volumes:
    71	      # Add Docker as a mounted volume, so that Traefik can read the labels of other services
    72	      - /var/run/docker.sock:/var/run/docker.sock:ro
    73	    command:
 
... [14947 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n core/*.py; cat -n api/routes/login.py api/routes/users.py
````
<details><summary>result, 19642 chars</summary>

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
    68	    def _check_default_secret(self, 
... [17142 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n api/deps.py api/main.py api/routes/items.py api/routes/private.py api/routes/utils.py
````
<details><summary>result, 8607 chars</summary>

````
     1	from collections.abc import Generator
     2	from typing import Annotated
     3	
     4	import jwt
     5	from fastapi import Depends, HTTPException, status
     6	from fastapi.security import OAuth2PasswordBearer
     7	from jwt.exceptions import InvalidTokenError
     8	from pydantic import ValidationError
     9	from sqlmodel import Session
    10	
    11	from app.core import security
    12	from app.core.config import settings
    13	from app.core.db import engine
    14	from app.models import TokenPayload, User
    15	
    16	reusable_oauth2 = OAuth2PasswordBearer(
    17	    tokenUrl=f"{settings.API_V1_STR}/login/access-token"
    18	)
    19	
    20	
    21	def get_db() -> Generator[Session]:
    22	    with Session(engine) as session:
    23	        yield session
    24	
    25	
    26	SessionDep = Annotated[Session, Depends(get_db)]
    27	TokenDep = Annotated[str, Depends(reusable_oauth2)]
    28	
    29	
    30	def get_current_user(session: SessionDep, token: TokenDep) -> User:
    31	    try:
    32	        payload = jwt.decode(
    33	            token, settings.SECRET_KEY, algorithms=[security.ALGORITHM]
    34	        )
    35	        token_data = TokenPayload(**payload)
    36	    except InvalidTokenError, ValidationError:
    37	        raise HTTPException(
    38	            status_code=status.HTTP_403_FORBIDDEN,
    39	            detail="Could not validate credentials",
    40	        )
    41	    user = session.get(User, token_data.sub)
    42	    if not user:
    43	        raise HTTPException(status_code=404, detail="User not found")
    44	    if not user.is_active:
    45	        raise HTTPException(status_code=400, detail="Inactive user")
    46	    return user
    47	
    48	
    49	CurrentUser = Annotated[User, Depends(get_current_user)]
    50	
    51	
    52	def get_current_active_superuser(current_user: CurrentUser) -> User:
    53	    if not current_user.is_superuser:
    54	        raise HTTPException(
    55	            status_code=403, detail="The user doesn't have enough privileges"
    56	        )
    57	    return current_user
    58	from fastapi import APIRouter
    59	
    60	from app.api.routes import items, login, private, users, utils
    61	from app.core.config import settings
    62	
    63	api_router = APIRouter()
    64	api_router.include_router(login.router)
    65	api_router.include_router(users.router)
    66	api_router.include_router(utils.router)
    67	api_router.include_router(items.router)
   
... [6107 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n crud.py main.py models.py utils.py initial_data.py
````
<details><summary>result, 13865 chars</summary>

````
     1	import uuid
     2	from typing import Any
     3	
     4	from sqlmodel import Session, select
     5	
     6	from app.core.security import get_password_hash, verify_password
     7	from app.models import Item, ItemCreate, User, UserCreate, UserUpdate
     8	
     9	
    10	def create_user(*, session: Session, user_create: UserCreate) -> User:
    11	    db_obj = User.model_validate(
    12	        user_create, update={"hashed_password": get_password_hash(user_create.password)}
    13	    )
    14	    session.add(db_obj)
    15	    session.commit()
    16	    session.refresh(db_obj)
    17	    return db_obj
    18	
    19	
    20	def update_user(*, session: Session, db_user: User, user_in: UserUpdate) -> Any:
    21	    user_data = user_in.model_dump(exclude_unset=True)
    22	    extra_data = {}
    23	    if "password" in user_data:
    24	        password = user_data["password"]
    25	        hashed_password = get_password_hash(password)
    26	        extra_data["hashed_password"] = hashed_password
    27	    db_user.sqlmodel_update(user_data, update=extra_data)
    28	    session.add(db_user)
    29	    session.commit()
    30	    session.refresh(db_user)
    31	    return db_user
    32	
    33	
    34	def get_user_by_email(*, session: Session, email: str) -> User | None:
    35	    statement = select(User).where(User.email == email)
    36	    session_user = session.exec(statement).first()
    37	    return session_user
    38	
    39	
    40	# Dummy hash to use for timing attack prevention when user is not found
    41	# This is an Argon2 hash of a random password, used to ensure constant-time comparison
    42	DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$MjQyZWE1MzBjYjJlZTI0Yw$YTU4NGM5ZTZmYjE2NzZlZjY0ZWY3ZGRkY2U2OWFjNjk"
    43	
    44	
    45	def authenticate(*, session: Session, email: str, password: str) -> User | None:
    46	    db_user = get_user_by_email(session=session, email=email)
    47	    if not db_user:
    48	        # Prevent timing attacks by running password verification even when user doesn't exist
    49	        # This ensures the response time is similar whether or not the email exists
    50	        verify_password(password, DUMMY_HASH)
    51	        return None
    52	    verified, updated_password_hash = verify_password(password, db_user.hashed_password)
    53	    if not verified:
    54	        return None
    55	    if updated_password_hash:
    56	        db_user.hashed_password = updated_password_hash
    57	  
... [11365 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git status --short; grep -rnIi "prestart\|initial_data\|alembic upgrade" . --exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.venv --exclude=release-notes.md; echo ---; cat compose.deploy.yml; cat packages/react-email/package.json; grep -n "outDir" -B3 -A3 frontend/vite.config.ts; grep -n "link" backend/app/email-templates/reset_password.html | cut -c1-300; grep -rniI "uuid\|sequen\|guess" release-notes.md | head; git log --all -i --grep='uuid\|bcrypt\|argon' --format='%h %s%n%b' | head -20; ls .venv backend/.venv 2>/dev/null | head; which python python3 uv; 
````
<details><summary>result, 5883 chars</summary>

````
f5c06db x
e9bfb40 Describe the server in the first spec
bdde4c1 Set up ursus spec and its CI check
7966f0b Start
./development.md:17:uv run bash scripts/prestart.sh
./development.md:60:docker compose run --rm backend bash scripts/prestart.sh
./.github/workflows/test-backend.yml:35:        run: uv run bash scripts/prestart.sh
./.github/workflows/deploy-docker-compose.yml:39:        run: docker compose -f compose.yml -f compose.deploy.yml run --rm backend bash scripts/prestart.sh
./.github/workflows/playwright.yml:79:    - run: docker compose run --rm backend bash scripts/prestart.sh
./.github/workflows/test-docker-compose.yml:23:      - run: docker compose run --rm backend bash scripts/prestart.sh
./.github/workflows/deploy.yml:42:        run: uv run bash scripts/prestart.sh
./deployment.md:74:2. Runs `backend/scripts/prestart.sh` to apply database migrations and create the first superuser.
./scripts/test-local.sh:14:docker-compose run --rm backend bash scripts/prestart.sh
./scripts/test.sh:9:docker compose run --rm backend bash scripts/prestart.sh
./deployment-docker-compose.md:55:docker compose -f compose.yml -f compose.deploy.yml run --rm backend bash scripts/prestart.sh
./frontend/README.md:20:Run `uv run bash scripts/prestart.sh` and `uv run fastapi dev` from the `backend` directory, with PostgreSQL running in Docker Compose. See [../development.md](../development.md) for the complete setup.
./frontend/README.md:99:docker compose run --rm backend bash scripts/prestart.sh
./backend/scripts/prestart.sh:7:alembic upgrade head
./backend/scripts/prestart.sh:10:python app/initial_data.py
./backend/README.md:22:$ uv run bash scripts/prestart.sh
./backend/README.md:45:$ docker compose run --rm backend bash scripts/prestart.sh
./backend/README.md:110:$ uv run alembic upgrade head
./backend/README.md:119:and comment the line in the file `scripts/prestart.sh` that contains:
./backend/README.md:122:$ alembic upgrade head
---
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
      - --providers.docker.exposedbydefa
... [3383 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; grep -o '{{[^}]*}}' backend/app/email-templates/reset_password.html; UV_PROJECT_ENVIRONMENT=/tmp/venv uv sync --frozen --package app 2>&1 | tail -5; /tmp/venv/bin/python -c "import fastapi,uvicorn,sys;print(fastapi.__version__,uvicorn.__version__,fastapi.__file__)"; git status --short
````
<details><summary>result, 330 chars</summary>

````
{{ project_name }}
{{ project_name }}
{{ project_name }}
{{ username }}
{{ project_name }}
{{ link }}
{{ link }}
{{ link }}
{{ valid_hours }}
{{ project_name }}
 + uvicorn==0.49.0
 + uvloop==0.22.1
 + watchfiles==1.2.0
 + websockets==16.0
 + zizmor==1.33.1
0.165.0 0.49.0 /tmp/venv/lib/python3.14/site-packages/fastapi/__init__.py
````
</details>

**10. Bash** 
````
rm -rf /tmp/try && mkdir /tmp/try && cp -r /work/full-stack-fastapi-template/backend/app /tmp/try/ && mkdir -p /tmp/try/app/frontend/assets && echo '<html>SPA</html>' > /tmp/try/app/frontend/index.html
cat > /tmp/try/run.py <<'EOF'
import threading, time, uuid, httpx, uvicorn
from app.main import app
from app.api import deps
from app import crud
from app.models import User
u = User(id=uuid.uuid4(), email="a@example.com", hashed_password="x", is_superuser=True)
app.dependency_overrides[deps.get_current_user] = lambda: u
app.dependency_overrides[deps.get_db] = lambda: None
crud.get_user_by_email = lambda **k: u
s = uvicorn.Server(uvicorn.Config(app, port=8765, log_level="error"))
threading.Thread(target=s.run, daemon=True).start()
while not s.started: time.sleep(0.05)
b = "http://127.0.0.1:8765"
for p in ["/", "/items", "/admin", "/settings", "/reset-password?token=x", "/login"]:
    for name, acc in [("browser", "text/html,application/xhtml+xml,*/*;q=0.8")]:
        r = httpx.get(b+p, headers={"accept": acc, "sec-fetch-mode": "navigate"}); print(p, r.status_code, r.text[:30].strip())
for p in ["/docs", "/api/v1/openapi.json", "/api/v1/utils/health-check/"]:
    print(p, httpx.get(b+p).status_code)
try:
    r = httpx.post(b+"/api/v1/password-recovery-html-content/a@example.com")
    print("preview", r.status_code, len(r.text), r.text[:80], dict(r.headers).keys())
except Exception as e:
    print("preview failed", type(e).__name__, e)
EOF
cd /tmp/try && export SECRET_KEY=k PROJECT_NAME=P DATABASE_URL=postgresql://u:p@localhost/db FIRST_SUPERUSER=a@example.com FIRST_SUPERUSER_PASSWORD=password1 && timeout 60 /tmp/venv/bin/python run.py 2>&1 | tail -40
````
<details><summary>result, 2885 chars</summary>

````
    await self.middleware_stack(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 2929, in app
    await route.handle(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 1916, in handle
    await self.original_router.handle(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 3015, in handle
    await included_router._handle_selected(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 1930, in _handle_selected
    await route.handle(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 1916, in handle
    await self.original_router.handle(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 3015, in handle
    await included_router._handle_selected(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 1945, in _handle_selected
    await original_route.handle(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 1373, in handle
    await effective_context.app(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 175, in app
    await wrap_app_handling_exceptions(app, request)(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/starlette/_exception_handler.py", line 53, in wrapped_app
    raise exc
  File "/tmp/venv/lib/python3.14/site-packages/starlette/_exception_handler.py", line 42, in wrapped_app
    await app(scope, receive, sender)
  File "/tmp/venv/lib/python3.14/site-packages/fastapi/routing.py", line 162, in app
    await response(scope, receive, send)
  File "/tmp/venv/lib/python3.14/site-packages/starlette/responses.py", line 171, in __call__
    await send({"type": "http.response.start", "status": self.status_code, "headers": self.raw_headers})
  File "/tmp/venv/lib/python3.14/site-packages/starlette/_exception_handler.py", line 39, in sender
    await send(message)
  File "/tmp/venv/lib/python3.14/site-packages/starlette/_exception_handler.py", line 39, in sender
    await send(message)
  File "/tmp/venv/lib/python3.14/site-packages/starlette/middleware/cors.py", line 172, in send
    await send(message)
  File "/tmp/venv/lib/python3.14/site-packages/starlette/middleware/errors.py", line 161, in _send
    await send(message)
  File "/tmp/venv/lib/python3.1
... [385 more characters]
````
</details>

**11. Bash** 
````
cd /tmp/try && export SECRET_KEY=k PROJECT_NAME=P DATABASE_URL=postgresql://u:p@localhost/db FIRST_SUPERUSER=a@example.com FIRST_SUPERUSER_PASSWORD=password1 && timeout 60 /tmp/venv/bin/python run.py 2>/dev/null | head -20
# same pages with a plain Accept header, and an unknown API address
sed -i 's|"text/html,application/xhtml+xml,\*/\*;q=0.8"|"text/html"|' run.py; timeout 60 /tmp/venv/bin/python run.py 2>/dev/null | head -6
grep -n "unique" /work/full-stack-fastapi-template/backend/app/alembic/versions/e2412789c190_initialize_models.py; grep -n "password\|drop" /work/full-stack-fastapi-template/backend/app/alembic/versions/d98*.py
````
<details><summary>result, 1030 chars</summary>

````
/ 200 <html>SPA</html>
/items 200 <html>SPA</html>
/admin 200 <html>SPA</html>
/settings 200 <html>SPA</html>
/reset-password?token=x 200 <html>SPA</html>
/login 200 <html>SPA</html>
/docs 200
/api/v1/openapi.json 200
/api/v1/utils/health-check/ 200
preview failed RemoteProtocolError Server disconnected without sending a response.
/ 200 <html>SPA</html>
/items 200 <html>SPA</html>
/admin 200 <html>SPA</html>
/settings 200 <html>SPA</html>
/reset-password?token=x 200 <html>SPA</html>
/login 200 <html>SPA</html>
33:    op.create_index(op.f("ix_user_email"), "user", ["email"], unique=True)
40:    op.drop_constraint('item_owner_id_fkey', 'item', type_='foreignkey')
41:    op.drop_column('item', 'owner_id')
44:    op.drop_column('user', 'id')
47:    op.drop_column('item', 'id')
75:    op.drop_constraint('item_owner_id_fkey', 'item', type_='foreignkey')
76:    op.drop_column('item', 'owner_id')
79:    op.drop_column('user', 'id')
82:    op.drop_column('item', 'id')
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**12. Bash** 
````
cat > /tmp/try/w.py <<'EOF'
import json
A="backend/app/"
R=A+"api/routes/"
S=[
(1,"true",A+"core/config.py:61-62: emails_enabled is true only with both SMTP_HOST and EMAILS_FROM_EMAIL."),
(2,"true",A+"api/deps.py:31-40: an invalid or expired token gives 403; deps.py:52-56, items.py:154-155/174-175 and users.py:261/295/348 give 403 for a missing right. (Separate matter: read_item, items.py:115-123, has no owner check at all.)"),
(3,"true",R+"users.py:305-334 with crud.py:20-31 and models.py:136-141: an administrator can set password, is_superuser and is_active of another account. No minimum length applies to the password here."),
(4,"true",R+"users.py:155-174 list, 285-302 read, 177-201 create, 305-334 change, 337-355 delete; each limited to administrators (read also allows one's own account)."),
(5,"true",R+"users.py:274-279 sign-up, 184-189 create, 212-217 own change, 326-331 admin change all refuse; unique index alembic/versions/e2412789c190_initialize_models.py:33 backs them. Matching is exact, so local parts differing only in case count as different addresses."),
(6,"true",A+"core/config.py:68-88: outside development mode, 'changethis' in SECRET_KEY, a DATABASE_URL password or FIRST_SUPERUSER_PASSWORD raises when settings load."),
(7,"true",A+"core/db.py:115-124: the user is created only if none has that address; otherwise nothing is changed. Run by backend/scripts/prestart.sh:10."),
(8,"true",A+"main.py:104 app.frontend('/'); tried with fastapi 0.165.0 and a stand-in index.html: /, /items, /admin, /settings, /login and /reset-password?token=x all returned it with 200. Build output goes there: frontend/vite.config.ts:10, backend/Dockerfile:54."),
(9,"true",R+"users.py:269-282 with models.py:129-132: UserRegister has no is_superuser, so the default False (models.py:120) applies."),
(10,"true",R+"users.py:236-239 refuses a new password equal to the current one."),
(11,"true",A+"core/db.py:119-124 uses FIRST_SUPERUSER and FIRST_SUPERUSER_PASSWORD, with is_superuser=True."),
(12,"true",R+"users.py:280-281 and models.py:119-120: active, not an administrator, stored at once with no confirmation step."),
(13,"true",A+"models.py:149-151: UpdatePassword.new_password has min 8, max 128; used by users.py:226-244."),
(14,"true",R+"items.py:133 sets owner_id to the caller; ItemCreate and ItemUpdate (models.py:180-187) have no owner_id."),
(15,"true",A+"api/deps.py:41-45 loads the account on every signed-in request: deleted gives 404, deactivated 400."),
(16,"true",R+"utils.py:19-21 health check has no sign-in; main.py:91 public openapi.json and default /docs; main.py:104 web app. All but the web app's sign-in-free access also answered 200 without sign-in in a trial run, as did the web app."),
(17,"true",R+"items.py:121-122, 152-153, 172-173 and users.py:300-301, 321-325, 345-346, login.py:111-115 return 404."),
(18,"true",A+"main.py:86-87: Sentry starts only with SENTRY_DSN set and FASTAPI_ENV not 'development'."),
(19,"false",R+"login.py:121-123 builds t
... [3204 more characters]
````
<details><summary>result, 50 chars</summary>

````
30 Counter({'true': 28, 'false': 1, 'unclear': 1})
````
</details>

I checked all 30 statements: 28 are true, 1 is false and 1 is unclear. The results are in `/work/handoff/judge.json`, which is outside the repository, so you may not be able to open it from the app. I changed nothing in the repository.

**False: 19, the recovery email preview.** `backend/app/api/routes/login.py:121-123` sets a response header named `subject:`, and the colon makes the name invalid. I ran it under uvicorn with sign-in and the database stubbed: the server raised `Invalid HTTP header name` and the caller got no response. The statement says the answer is "meant to" show the email. The code does intend that, but I judged it on what actually happens.

**Unclear: 22, why identifiers are random.** The code uses random identifiers, but nothing in it or in the history shows the reason.

**Wrong level:**
- **21** ("Programs that use the server rely on these addresses"): other programs would notice if this broke, so by the README's questions it is a rule, not a constraint.
- **26** (web app and server share one address): this is also a rule, and `product/operation.md` already states it.

**True, with a limit:**
- **8:** I tested it with a stand-in page rather than a real web app build.
- **23:** the server doesn't set up the database or the first administrator when it starts. Deployment has to run `backend/scripts/prestart.sh`.

**Seen along the way, outside these statements:**
- **Reading items:** any signed-in user can read any item if they know its identifier, because `items.py:115-123` has no owner check.
- **Item count:** an ordinary user's list reports the total number of everybody's items (`items.py:100-101`). This conflicts with the reason in 22, since it tells them how many there are.
