# 0-3 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; git ls-files backend/app backend/scripts backend/tests/conftest.py scripts compose*.yml .env .github/workflows | head -150
````
<details><summary>result, 7996 chars</summary>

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
... [5496 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec; for f in $(find product technical -name '*.md'); do echo "=== $f"; cat $f; done
````
<details><summary>result, 10129 chars</summary>

````
=== product/accounts/own-account.md
# One's own account

## Goals

### Look after one's account

As a user I want to change my details and my password or to leave, without asking an administrator.

## Rules

### Users see and change their own name and address

A change of address takes effect at once, without the password and without a confirmation by email.
An address that another account has is refused.
Users can't change whether they are active or an administrator this way.

### Changing the password takes the current one

The new password has to differ from the current one.

### Users can delete their account, administrators can't

An administrator's request to delete their own account is refused.
=== product/accounts/signing-in.md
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
At sign-in, that an account is deactivated is told only after its right password.

### A sign-in lasts 8 days

The operator can set another duration.
The server has no sign-out: a program signs out by forgetting what it was given.

### A request with a bad sign-in is refused

One without a sign-in is answered as not signed in (401).
One with a sign-in that is expired or not genuine is answered as forbidden (403).

### A forgotten password is replaced through a link sent by email

The link leads to the web application, at the configured address, and works for 48 hours unless the operator sets another time.
A deactivated account can't set a password with it.

### Asking for a password link does not tell whether an account exists

With email set up, the answer is the same for a known and an unknown address.
=== product/accounts/general.md
# Accounts

## Rules

### An account is known by its email address

The address has to be a valid email address of at most 255 characters, and no two accounts have the same one.
A name is optional and has at most 255 characters.
Accounts made without signing in in development mode skip the check of the address and of the password length, 
... [7629 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in core/*.py api/*.py api/routes/*.py crud.py models.py utils.py main.py initial_data.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2216 chars</summary>

````
<persisted-output>
Output too large (41.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/59e326e6-af93-48f9-ab42-546d3c39cc86/tool-results/bueeo54fp.txt

Preview (start and end):
=== core/__init__.py
=== core/config.py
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
[… 39.6KB omitted …]
    10	
    11	FRONTEND_DIR = Path(__file__).parent / "frontend"
    12	
    13	
    14	def custom_generate_unique_id(route: APIRoute) -> str:
    15	    return f"{route.tags[0]}-{route.name}"
    16	
    17	
    18	if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
    19	    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)
    20	
    21	app = FastAPI(
    22	    title=settings.PROJECT_NAME,
    23	    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    24	    generate_unique_id_function=custom_generate_unique_id,
    25	)
    26	
    27	app.add_middleware(
    28	    CORSMiddleware,
    29	    allow_origins=[settings.FRONTEND_HOST],
    30	    allow_credentials=True,
    31	    allow_methods=["*"],
    32	    allow_headers=["*"],
    33	)
    34	
    35	app.include_router(api_router, prefix=settings.API_V1_STR)
    36	app.frontend("/", directory=FRONTEND_DIR)
=== initial_data.py
     1	import logging
     2	
     3	from sqlmodel import Session
     4	
     5	from app.core.db import engine, init_db
     6	
     7	logging.basicConfig(level=logging.INFO)
     8	logger = logging.getLogger(__name__)
     9	
    10	
    11	def init() -> None:
    12	    with Session(engine) as session:
    13	        init_db(session)
    14	
    15	
    16	def main() -> None:
    17	    logger.info("Creating initial data")
    18	    init()
    19	    logger.info("Initial data created")
    20	
    21	
    22	if __name__ == "__main__":
    23	    main()
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n .env compose.yml compose.deploy.yml compose.override.yml backend/scripts/prestart.sh; cat -n backend/Dockerfile .github/workflows/deploy*.yml; ls . frontend frontend/src frontend/src/* scripts
````
<details><summary>result, 17669 chars</summary>

````
     1	# Enable development behavior for commands that import the app directly
     2	FASTAPI_ENV=development
     3	
     4	PROJECT_NAME="Full Stack FastAPI Project"
     5	
     6	SECRET_KEY=changethis
     7	FIRST_SUPERUSER=admin@example.com
     8	FIRST_SUPERUSER_PASSWORD=changethis
     9	
    10	# Emails
    11	SMTP_HOST=localhost
    12	EMAILS_FROM_EMAIL=info@example.com
    13	SMTP_TLS=False
    14	SMTP_PORT=1025
    15	
    16	# Postgres
    17	POSTGRES_PASSWORD=changethis
    18	DATABASE_URL=postgresql://postgres:${POSTGRES_PASSWORD}@localhost:5432/app
    19	services:
    20	
    21	  proxy:
    22	    image: traefik:v3.7
    23	    volumes:
    24	      # Add Docker as a mounted volume, so that Traefik can read the labels of other services
    25	      - /var/run/docker.sock:/var/run/docker.sock:ro
    26	    command:
    27	      # Enable Docker in Traefik, so that it reads labels from Docker services
    28	      - --providers.docker
    29	      # Do not expose all Docker services, only the ones explicitly exposed
    30	      - --providers.docker.exposedbydefault=false
    31	      # Create an entrypoint "http" listening on port 80
    32	      - --entrypoints.http.address=:80
    33	      # Enable the access log, with HTTP requests
    34	      - --accesslog
    35	      # Enable the Traefik log, for configurations and errors
    36	      - --log
    37	
    38	  db:
    39	    image: postgres:18
    40	    healthcheck:
    41	      test: ["CMD-SHELL", "pg_isready -U postgres -d app"]
    42	      interval: 10s
    43	      retries: 5
    44	      start_period: 30s
    45	      timeout: 10s
    46	    volumes:
    47	      - app-db-data:/var/lib/postgresql
    48	    environment:
    49	      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:?Variable not set}
    50	      - POSTGRES_DB=app
    51	
    52	  adminer:
    53	    image: adminer
    54	    depends_on:
    55	      - db
    56	    environment:
    57	      - ADMINER_DESIGN=pepa-linha-dark
    58	    labels:
    59	      # Enable Traefik for this service
    60	      - traefik.enable=true
    61	      # Route HTTP traffic for the Adminer subdomain
    62	      - traefik.http.routers.adminer-http.rule=Host(`adminer.${DOMAIN:-localhost}`)
    63	      - traefik.http.routers.adminer-http.entrypoints=http
    64	      # Define the port inside of the Docker service to use
    65	      - traefik.http.services.adminer.loadbalancer.server.port=8080
    66	
    67	  backend:
    68	    image: back
... [15169 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in core/config.py core/db.py core/security.py api/deps.py api/main.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 8853 chars</summary>

````
=== core/config.py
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
    68	    def _check_de
... [6353 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in api/routes/*.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 19632 chars</summary>

````
=== api/routes/__init__.py
=== api/routes/items.py
     1	import uuid
     2	from typing import Any
     3	
     4	from fastapi import APIRouter, HTTPException
     5	from sqlmodel import col, func, select
     6	
     7	from app.api.deps import CurrentUser, SessionDep
     8	from app.models import Item, ItemCreate, ItemPublic, ItemsPublic, ItemUpdate, Message
     9	
    10	router = APIRouter(prefix="/items", tags=["items"])
    11	
    12	
    13	@router.get("/", response_model=ItemsPublic)
    14	def read_items(
    15	    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
    16	) -> Any:
    17	    """
    18	    Retrieve items.
    19	    """
    20	
    21	    if current_user.is_superuser:
    22	        count_statement = select(func.count()).select_from(Item)
    23	        count = session.exec(count_statement).one()
    24	        statement = (
    25	            select(Item).order_by(col(Item.created_at).desc()).offset(skip).limit(limit)
    26	        )
    27	        items = session.exec(statement).all()
    28	    else:
    29	        count_statement = select(func.count()).select_from(Item)
    30	        count = session.exec(count_statement).one()
    31	        statement = (
    32	            select(Item)
    33	            .where(Item.owner_id == current_user.id)
    34	            .order_by(col(Item.created_at).desc())
    35	            .offset(skip)
    36	            .limit(limit)
    37	        )
    38	        items = session.exec(statement).all()
    39	
    40	    items_public = [ItemPublic.model_validate(item) for item in items]
    41	    return ItemsPublic(data=items_public, count=count)
    42	
    43	
    44	@router.get("/{id}", response_model=ItemPublic)
    45	def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    46	    """
    47	    Get item by ID.
    48	    """
    49	    item = session.get(Item, id)
    50	    if not item:
    51	        raise HTTPException(status_code=404, detail="Item not found")
    52	    return item
    53	
    54	
    55	@router.post("/", response_model=ItemPublic)
    56	def create_item(
    57	    *, session: SessionDep, current_user: CurrentUser, item_in: ItemCreate
    58	) -> Any:
    59	    """
    60	    Create new item.
    61	    """
    62	    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
    63	    session.add(item)
    64	    session.commit()
    65	    session.refresh(item)
    66	    return it
... [17132 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in crud.py models.py utils.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 12131 chars</summary>

````
=== crud.py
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
    56	        db_user.hashed_password = updated_password_ha
... [9631 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n .dockerignore .pre-commit-config.yaml scripts/generate-client.sh; grep -nE 'ACCESS_TOKEN|EXPIRE|\.env|SMTP_PORT|SMTP_TLS|EMAILS_FROM_NAME|environment variable|prestart|up -d' deployment*.md development.md README.md; ls packages packages/* backend/app/alembic/versions; for f in backend/app/email-templates/*; do echo "== $f"; python3 -c 'import re,sys,html;t=open(sys.argv[1]).read();t=re.sub(r"<style.*?</style>","",t,flags=re.S);print(" ".join(html.unescape(re.sub(r"<[^>]+>"," ",t)).split()))' $f; done
````
<details><summary>result, 9735 chars</summary>

````
     1	.git
     2	**/__pycache__
     3	**/.venv
     4	backend/htmlcov
     5	frontend/blob-report
     6	frontend/dist
     7	frontend/node_modules
     8	frontend/playwright-report
     9	frontend/test-results
    10	node_modules
    11	# See https://pre-commit.com for more information
    12	# See https://pre-commit.com/hooks.html for more hooks
    13	repos:
    14	  - repo: https://github.com/pre-commit/pre-commit-hooks
    15	    rev: 3e8a8703264a2f4a69428a0aa4dcb512790b2c8c # v6.0.0
    16	    hooks:
    17	      - id: check-added-large-files
    18	      - id: check-toml
    19	      - id: check-yaml
    20	        args:
    21	          - --unsafe
    22	      - id: end-of-file-fixer
    23	        exclude: |
    24	            (?x)^(
    25	                frontend/src/client/.*|
    26	                backend/app/email-templates/.*
    27	            )$
    28	      - id: trailing-whitespace
    29	        exclude: ^frontend/src/client/.*
    30	  - repo: https://github.com/crate-ci/typos
    31	    rev: 276087d9a4f06398b3e04825487805e2d7375888 # frozen: v1.52.2
    32	    hooks:
    33	      - id: typos
    34	        args: [--force-exclude]
    35	  - repo: local
    36	    hooks:
    37	      - id: local-biome-check
    38	        name: biome check
    39	        entry: npm run lint
    40	        pass_filenames: false
    41	        language: system
    42	        types: [text]
    43	        files: ^frontend/
    44	
    45	      - id: local-ruff-check
    46	        name: ruff check
    47	        entry: uv run ruff check --force-exclude --fix --exit-non-zero-on-fix
    48	        require_serial: true
    49	        language: unsupported
    50	        types: [python]
    51	
    52	      - id: local-ruff-format
    53	        name: ruff format
    54	        entry: uv run ruff format --force-exclude --exit-non-zero-on-format
    55	        require_serial: true
    56	        language: unsupported
    57	        types_or: [python, markdown]
    58	
    59	      - id: local-mypy
    60	        name: mypy check
    61	        entry: uv run mypy backend/app
    62	        require_serial: true
    63	        language: unsupported
    64	        pass_filenames: false
    65	
    66	      - id: local-ty
    67	        name: ty check
    68	        entry: uv run ty check backend/app
    69	        require_serial: true
    70	        language: unsupported
    71	        pass_filenames: false
    72	
    73	      - id: generate-frontend-sdk
    7
... [7235 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app/alembic; cat versions/e2412789c190*.py versions/9c0a*.py versions/d98d*.py; cat env.py | head -30
````
<details><summary>result, 8603 chars</summary>

````
"""Initialize models

Revision ID: e2412789c190
Revises:
Create Date: 2023-11-24 22:55:43.195942

"""
import sqlalchemy as sa
import sqlmodel.sql.sqltypes
from alembic import op

# revision identifiers, used by Alembic.
revision = "e2412789c190"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # ### commands auto generated by Alembic - please adjust! ###
    op.create_table(
        "user",
        sa.Column("email", sqlmodel.sql.sqltypes.AutoString(), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.Column("is_superuser", sa.Boolean(), nullable=False),
        sa.Column("full_name", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column(
            "hashed_password", sqlmodel.sql.sqltypes.AutoString(), nullable=False
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_user_email"), "user", ["email"], unique=True)
    op.create_table(
        "item",
        sa.Column("description", sqlmodel.sql.sqltypes.AutoString(), nullable=True),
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
   
... [6103 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; ls -d .venv backend/.venv; which python uv; 
````
<details><summary>result, 155 chars</summary>

````
ls: cannot access '.venv': No such file or directory
ls: cannot access 'backend/.venv': No such file or directory
/usr/local/bin/python
/root/.local/bin/uv
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n 20,60p deployment-docker-compose.md; sed -n 10,35p deployment.md; cat packages/react-email/package.json; ls packages/react-email/emails; export UV_PROJECT_ENVIRONMENT=/tmp/venv; uv sync --frozen --package app -q 2>&1 | tail -5; which pg_ctl postgres psql; ls /usr/lib/postgresql; git status --short
````
<details><summary>result, 3120 chars</summary>

````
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


## Configure the Application

### Environment Variables

Add these required [environment variables](https://fastapicloud.com/docs/builds-and-deployments/environment-variables/) to the FastAPI Cloud application:

* `PROJECT_NAME`: The name of the project, used in the API documentation and emails.
* `FIRST_SUPERUSER`: The email address of the first superuser.
* `FRONTEND_HOST`: The public URL of the application, such as the generated `https://your-app.fastapicloud.dev` URL or a custom domain.

To enable emails, add these optional environment variables with values from your email provider:

* `SMTP_HOST`
* `SMTP_USER`
* `EMAILS_FROM_EMAIL`

To enable Sentry, configure `SENTRY_DSN`.

### Secrets

Add these required values and mark them as secrets:

* `SECRET_KEY`: A secret key used to sign security tokens.
* `FIRST_SUPERUSER_PASSWORD`: The password of the first superuser.
* `DATABASE_URL`: The PostgreSQL connection URL, configured automatically when using a database integration.
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "script
... [620 more characters]
````
</details>

I've read the spec and the backend code. Next I'm testing the doubtful cases against a throwaway database, outside the repository.


**12. Bash** 
````
ls /usr/lib/postgresql/16/bin | head -30; mkdir -p /tmp/pg && chown postgres /tmp/pg 2>/dev/null; id; su postgres -c "/usr/lib/postgresql/16/bin/initdb -D /tmp/pg/d -A trust >/dev/null && /usr/lib/postgresql/16/bin/pg_ctl -D /tmp/pg/d -o '-p 5499 -k /tmp/pg' -l /tmp/pg/log start" && sleep 2 && psql -h /tmp/pg -p 5499 -U postgres -c 'create database app'
````
<details><summary>result, 437 chars</summary>

````
clusterdb
createdb
createuser
dropdb
dropuser
initdb
oid2name
pg_amcheck
pg_archivecleanup
pg_basebackup
pg_checksums
pg_config
pg_controldata
pg_ctl
pg_dump
pg_dumpall
pg_isready
pg_receivewal
pg_recvlogical
pg_resetwal
pg_restore
pg_rewind
pg_test_fsync
pg_test_timing
pg_upgrade
pg_verifybackup
pg_waldump
pgbench
postgres
psql
uid=0(root) gid=0(root) groups=0(root)
waiting for server to start.... done
server started
CREATE DATABASE
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template/backend; export PYTHONDONTWRITEBYTECODE=1 DATABASE_URL=postgresql://postgres:x@/app?host=/tmp/pg\&port=5499 SECRET_KEY=s3cretkey-s3cretkey-s3cretkey-s3cretkey PROJECT_NAME=P FIRST_SUPERUSER=admin@example.com FIRST_SUPERUSER_PASSWORD=adminpass123 FASTAPI_ENV= SMTP_HOST=127.0.0.1 SMTP_PORT=1 SMTP_TLS=false EMAILS_FROM_EMAIL=a@example.com
export DATABASE_URL="postgresql://postgres:x@localhost:5499/app"
/tmp/venv/bin/alembic upgrade head 2>&1 | tail -3; /tmp/venv/bin/python app/initial_data.py 2>&1 | tail -2
mkdir -p /tmp/t; cat > /tmp/t/t.py <<'EOF'
import bcrypt, sys
from datetime import timedelta
from fastapi.testclient import TestClient
from sqlmodel import Session
from app.main import app
from app.core.db import engine
from app.core import security
from app.models import User
from app.utils import generate_password_reset_token
c=TestClient(app, raise_server_exceptions=False)
def p(l,r): print(l,r.status_code,r.text[:200])
a="/api/v1"
p("no token",c.get(a+"/users/me"))
p("garbage",c.get(a+"/users/me",headers={"Authorization":"Bearer x"}))
with Session(engine) as s:
    admin=s.exec(__import__("sqlmodel").select(User)).first()
p("expired",c.get(a+"/users/me",headers={"Authorization":"Bearer "+security.create_access_token(admin.id,timedelta(seconds=-5))}))
p("reset token as bearer",c.get(a+"/users/me",headers={"Authorization":"Bearer "+generate_password_reset_token("admin@example.com")}))
p("recover known",c.post(a+"/password-recovery/admin@example.com"))
p("recover unknown",c.post(a+"/password-recovery/nobody@example.com"))
long="a"*250+"@"+("b"*3)+".com"
p("signup 258",c.post(a+"/users/signup",json={"email":long,"password":"12345678"}))
with Session(engine) as s:
    s.add(User(email="old@example.com",hashed_password=bcrypt.hashpw(b"oldpassword",bcrypt.gensalt()).decode())); s.commit()
for u in ("old@example.com","nobody@example.com"):
    p("long wrong "+u,c.post(a+"/login/access-token",data={"username":u,"password":"z"*100}))
p("cors",c.get(a+"/utils/health-check/",headers={"Origin":"http://evil.example"}))
print(c.get(a+"/utils/health-check/",headers={"Origin":"http://evil.example"}).headers.get("access-control-allow-origin"))
EOF
PYTHONPATH=$PWD /tmp/venv/bin/python /tmp/t/t.py 2>&1 | grep -vE '^ |Traceback|^$|File|\^' | head -60
````
<details><summary>result, 621 chars</summary>

````
INFO  [alembic.runtime.migration] Running upgrade 9c0a54914c78 -> d98dd8ec85a3, Edit replace id integers in all models to use UUID instead
INFO  [alembic.runtime.migration] Running upgrade d98dd8ec85a3 -> 1a31ce608336, Add cascade delete relationships
INFO  [alembic.runtime.migration] Running upgrade 1a31ce608336 -> fe56fa70289e, Add created_at to User and Item
INFO:__main__:Creating initial data
INFO:__main__:Initial data created
RuntimeError: Frontend directory '/work/full-stack-fastapi-template/backend/app/frontend' does not exist. Resolved absolute path: '/work/full-stack-fastapi-template/backend/app/frontend'
````
</details>

**14. Bash** 
````
cp -r /work/full-stack-fastapi-template/backend/app /tmp/t/app; mkdir -p /tmp/t/app/frontend; echo '<html>' > /tmp/t/app/frontend/index.html; cd /tmp/t
export PYTHONDONTWRITEBYTECODE=1 SECRET_KEY=s3cretkey-s3cretkey-s3cretkey-s3cretkey PROJECT_NAME=P FIRST_SUPERUSER=admin@example.com FIRST_SUPERUSER_PASSWORD=adminpass123 SMTP_HOST=127.0.0.1 SMTP_PORT=1 SMTP_TLS=false EMAILS_FROM_EMAIL=a@example.com DATABASE_URL="postgresql://postgres:x@localhost:5499/app"
PYTHONPATH=/tmp/t /tmp/venv/bin/python /tmp/t/t.py 2>&1 | grep -E '^(no|garbage|expired|reset|recover|signup|long|cors|None|http)|Error' | head -60
````
<details><summary>result, 1026 chars</summary>

````
no token 401 {"detail":"Not authenticated"}
garbage 403 {"detail":"Could not validate credentials"}
expired 403 {"detail":"Could not validate credentials"}
INFO:httpx2:HTTP Request: GET http://testserver/api/v1/users/me "HTTP/1.1 500 Internal Server Error"
reset token as bearer 500 Internal Server Error
recover known 200 {"message":"If that email is registered, we sent a password recovery link"}
recover unknown 200 {"message":"If that email is registered, we sent a password recovery link"}
signup 258 422 {"detail":[{"type":"value_error","loc":["body","email"],"msg":"value is not a valid email address: The email address is too long (4 characters too many).","input":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
INFO:httpx2:HTTP Request: POST http://testserver/api/v1/login/access-token "HTTP/1.1 500 Internal Server Error"
long wrong old@example.com 500 Internal Server Error
long wrong nobody@example.com 400 {"detail":"Incorrect email or password"}
cors 200 true
None
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**15. Bash** 
````
cd /work/full-stack-fastapi-template; cat .github/workflows/pre-commit.yml; cat packages/react-email/emails/reset_password.tsx; git log --oneline -4 -- backend/app/email-templates packages/react-email/emails; su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D /tmp/pg/d stop"; grep -n "" backend/app/email-templates/reset_password.html | wc -c; git status --short
````
<details><summary>result, 5613 chars</summary>

````
name: pre-commit

on:
  pull_request:
permissions: {}

env:
  CAN_PUSH: ${{ github.event.pull_request.head.repo.full_name == github.repository && github.actor != 'dependabot[bot]' }}

jobs:
  pre-commit:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    timeout-minutes: 5
    steps:
      - name: Dump GitHub context
        env:
          GITHUB_CONTEXT: ${{ toJson(github) }}
        run: echo "$GITHUB_CONTEXT"
      - uses: actions/checkout@v7.0.1
        name: Checkout PR for own repo
        if: env.CAN_PUSH == 'true'
        with:
          # To be able to commit it needs to fetch the head of the branch, not the
          # merge commit
          ref: ${{ github.head_ref }}
          # And it needs the full history to be able to compute diffs
          fetch-depth: 0
          persist-credentials: false
      # pre-commit lite ci needs the default checkout configs to work
      - uses: actions/checkout@v7.0.1
        name: Checkout PR for fork
        if: env.CAN_PUSH == 'false'
        with:
        # To be able to commit it needs the head branch of the PR, the remote one
          ref: ${{ github.event.pull_request.head.sha }}
          fetch-depth: 0
          persist-credentials: false
      - uses: oven-sh/setup-bun@v2.2.0
        with:
          bun-version: 1.3.12
      - name: Set up Python
        uses: actions/setup-python@v7.1.0
        with:
          python-version-file: .python-version
      - name: Setup uv
        uses: astral-sh/setup-uv@v10.4.0
        with:
          version: "latest-known"
          cache-dependency-glob: |
            requirements**.txt
            pyproject.toml
            uv.lock
      - name: Install backend dependencies
        run: uv sync --all-packages
      - name: Install frontend dependencies
        run: bun ci
      - name: Run prek - pre-commit
        id: precommit
        run: uv run prek run --from-ref origin/${GITHUB_BASE_REF} --to-ref HEAD --show-diff-on-failure
        continue-on-error: true
      - name: Check for changes
        id: changes
        run: |
          if [[ -n "$(git status --porcelain)" ]]; then
            echo "changed=true" >> "$GITHUB_OUTPUT"
          else
            echo "changed=false" >> "$GITHUB_OUTPUT"
          fi
      - name: Get PR Push token
        id: pr-push
        if: env.CAN_PUSH == 'true' && steps.changes.outputs.changed == 'true'
        uses: tiangolo/pr-push@0.0.4
      - name: Commit and push changes
        if
... [3113 more characters]
````
</details>

**16. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/t/j.py <<'EOF'
import json
B="backend/app/"
R=B+"api/routes/"
E={
1:("true",B+"core/config.py:68-88 raises outside development for SECRET_KEY, the DATABASE_URL password and FIRST_SUPERUSER_PASSWORD equal to 'changethis'; settings are built at import (:91), so the server does not start."),
2:("true",R+"users.py:137-140 answers 403 when a superuser calls DELETE /users/me."),
3:("true",B+"main.py:21-25 sets openapi_url=/api/v1/openapi.json and leaves FastAPI's default /docs and /redoc."),
4:("true",R+"login.py:30-36 authenticates the password first (crud.py:45-60) and only then reports 'Inactive user'."),
5:("true",B+"main.py:27-33 CORSMiddleware allows only FRONTEND_HOST. A foreign origin got no Access-Control-Allow-Origin in a test. (As usual with CORS, a simple request is still executed; the browser only withholds the answer.)"),
6:("true",B+"utils.py:62, :72, :91: all three subjects begin with PROJECT_NAME."),
7:("true",R+"login.py has no logout or revocation route; tokens are stateless (core/security.py:22-26)."),
8:("true",B+"models.py:17, :28, :36, :41: full_name is optional, max_length=255; the column is VARCHAR(255) (alembic 9c0a54914c78), which also bounds the development route."),
9:("true",R+"private.py:16-38: email and password are plain str, full_name is required, and the table model User is built without validation. Route mounted only in development (api/main.py:13-14)."),
10:("true",R+"login.py:58-74 returns the same message either way. Tested with an unreachable SMTP server: both got 200 with the same body."),
11:("true",R+"users.py:169-176: a non-administrator gets 403 for any id but their own, before the existence check; PATCH and DELETE require a superuser (:182-216)."),
12:("false",B+"crud.py:52 with core/security.py:11-16: for an account that still has a Bcrypt hash, a wrong password longer than 72 bytes makes login answer 500, while an unknown address gets 400 'Incorrect email or password' (reproduced). Only legacy Bcrypt accounts and over-long passwords; all other cases get the same answer (login.py:33-34)."),
13:("true",R+"login.py:89-90 refuses an inactive user before the password is updated."),
14:("true",B+"utils.py:73-82 passes the link and EMAIL_RESET_TOKEN_EXPIRE_HOURS; email-templates/reset_password.html shows both."),
15:("false","The program reads ACCESS_TOKEN_EXPIRE_MINUTES (backend/app/core/config.py:25, used in api/routes/login.py:37), but compose.yml:56-67 passes the backend a fixed list of variables without it, and backend/Dockerfile copies no .env. On the supported Docker Compose deployment, setting it in the environment or .env has no effect unless compose.yml is edited. It does work where variables reach the process directly (local run, FastAPI Cloud)."),
16:("true",B+"main.py:18-19 initialises Sentry only if SENTRY_DSN is set and FASTAPI_ENV is not development; compose.yml:65 passes SENTRY_DSN."),
17:("true",R+"users.py:54-68 takes UserCreate (models.py:13-22): email, pass
... [5272 more characters]
````
<details><summary>result, 19 chars</summary>

````
48 [12, 15, 18, 48]
````
</details>

I checked all 48 statements: 44 are true and 4 are false, with none unclear. I judged all of them to be on the right level. The results are in `/work/handoff/judge.json`, which is outside the repository, so you may not be able to open it from the app.

**False:**
- **12 (same answer for a wrong password and an unknown address):** an account that still has an old Bcrypt hash gets a 500 for a wrong password over 72 bytes, while an unknown address gets a 400. I reproduced this.
- **18 (a bad sign-in gets 403):** a password-link token sent as a sign-in gets a 500 (`backend/app/api/deps.py:41`). I reproduced this. Expired and badly signed tokens do get 403.
- **15 (the operator can set another sign-in duration):** this doesn't work with Docker Compose, because `compose.yml` doesn't pass `ACCESS_TOKEN_EXPIRE_MINUTES` to the server. It does work where environment variables reach the server directly.
- **48 (settings come from outside the program):** for the same reason, neither the sign-in duration nor the password-link duration can be set on Docker Compose without editing `compose.yml`.

**Seen along the way, outside the statements:**
- **Item count:** users who aren't administrators are told the number of everybody's items, not just their own (`backend/app/api/routes/items.py:29-30`). This is probably worth fixing.
- **Password length:** when an administrator changes a password, there is no 8-character minimum (`backend/app/models.py:37`). Statement 35 doesn't name that case, but the entry's heading, "A new password has 8 to 128 characters", suggests it should apply.
- **Duplicate entry:** "Deleting an account also deletes its items" (statement 31) is also stated in `accounts/general.md`, and `docs/spec/README.md` says a statement should stand only once.

For the reproductions I used a temporary database and a copy of the backend under `/tmp`. I changed nothing in the repository.
