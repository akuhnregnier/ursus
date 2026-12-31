# 0-1 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls docs/spec -R; git ls-files backend frontend/src compose*.yml .env scripts | grep -v -E 'node_modules|\.png|ui/' 
````
<details><summary>result, 10561 chars</summary>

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
... [8061 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec; for f in $(find product technical -name '*.md'); do echo "=== $f"; cat $f; done
````
<details><summary>result, 8347 chars</summary>

````
=== product/accounts/own-account.md
# One's own account

## Rules

### Anyone can sign up

No sign-in and no invitation are needed.
The password has 8 to 128 characters.
The new account is ordinary and active at once; the address is not confirmed.
Signing up with an address that has an account is refused and says so.

### People change their own name and address

The new address is not confirmed.
An address that another account has is refused.
They can't change their own kind of account or deactivate it this way.

### Changing one's password takes the current one

The new password has 8 to 128 characters and differs from the current one.

### Ordinary users can delete their account, administrators can't delete their own

Deleting an account removes it and all its items for good.

### Ordinary users see no account but their own

Asking for another one is refused in the same way whether it exists or not.
=== product/accounts/signing-in.md
# Signing in

## Rules

### Signing in takes address and password

The result is a token that the program sends with each later request.
A wrong address and a wrong password get the same answer.
With the right password, a deactivated account is refused and told that it is inactive.

### A sign-in lasts 8 days by default

After that the person signs in again.

### Deleting, deactivating or changing the kind of an account takes effect at once

This also holds for people who are signed in: a deleted or deactivated account can do nothing that needs a sign-in, and rights are those the account has now.

### A forgotten password is reset through a link sent by email

Anyone can ask for the link by giving an address, and it is sent only to an address that has an account.
While email is set up and working, the answer is the same whether the address has an account or not.
The link leads to the web app and works for 48 hours by default.
With it, a new password of 8 to 128 characters can be set without signing in, unless the account is deactivated.
=== product/accounts/general.md
# Accounts

## Goals

- As a person I want an account of my own, so that what I store is kept for me.
- As an administrator I want to manage who has an account and what they may do, so that only the right people use the product.

## Rules

### An account has an email address, a password and, if wanted, a name

The address is how the person signs in.
No two accounts have the same address, written the same way.
Address and name have at most 255 characters each.

... [5847 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; for f in app/api/deps.py app/api/main.py app/api/routes/*.py app/core/*.py app/crud.py app/models.py app/utils.py app/main.py app/initial_data.py scripts/prestart.sh; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2159 chars</summary>

````
<persisted-output>
Output too large (41.7KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/14f47f09-f94b-465a-ae7a-5ee099e6950f/tool-results/bebmxkrp5.txt

Preview (start and end):
=== app/api/deps.py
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
[… 39.9KB omitted …]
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
=== app/initial_data.py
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
=== scripts/prestart.sh
     1	#! /usr/bin/env bash
     2	
     3	set -e
     4	set -x
     5	
     6	# Run migrations
     7	alembic upgrade head
     8	
     9	# Create initial data in DB
    10	python app/initial_data.py
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; for f in .env compose.yml compose.deploy.yml compose.override.yml backend/Dockerfile backend/app/alembic/env.py backend/app/alembic/versions/*.py; do echo "=== $f"; cat -n $f; done; ls . frontend
````
<details><summary>result, 28212 chars</summary>

````
=== .env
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
=== compose.yml
     1	services:
     2	
     3	  proxy:
     4	    image: traefik:v3.7
     5	    volumes:
     6	      # Add Docker as a mounted volume, so that Traefik can read the labels of other services
     7	      - /var/run/docker.sock:/var/run/docker.sock:ro
     8	    command:
     9	      # Enable Docker in Traefik, so that it reads labels from Docker services
    10	      - --providers.docker
    11	      # Do not expose all Docker services, only the ones explicitly exposed
    12	      - --providers.docker.exposedbydefault=false
    13	      # Create an entrypoint "http" listening on port 80
    14	      - --entrypoints.http.address=:80
    15	      # Enable the access log, with HTTP requests
    16	      - --accesslog
    17	      # Enable the Traefik log, for configurations and errors
    18	      - --log
    19	
    20	  db:
    21	    image: postgres:18
    22	    healthcheck:
    23	      test: ["CMD-SHELL", "pg_isready -U postgres -d app"]
    24	      interval: 10s
    25	      retries: 5
    26	      start_period: 30s
    27	      timeout: 10s
    28	    volumes:
    29	      - app-db-data:/var/lib/postgresql
    30	    environment:
    31	      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:?Variable not set}
    32	      - POSTGRES_DB=app
    33	
    34	  adminer:
    35	    image: adminer
    36	    depends_on:
    37	      - db
    38	    environment:
    39	      - ADMINER_DESIGN=pepa-linha-dark
    40	    labels:
    41	      # Enable Traefik for this service
    42	      - traefik.enable=true
    43	      # Route HTTP traffic for the Adminer subdomain
    44	      - traefik.http.routers.adminer-http.rule=Host(`adminer.${DOMAIN:-localhost}`)
    45	      - traefik.http.routers.adminer-http.entrypoints=http
    46	      # Define the port inside of the Docker service to use
    47	      - traefik.http.services.adminer.loadbalancer.server.port=8080
    48	
    49	  backen
... [25712 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/api/deps.py app/api/main.py app/api/routes/users.py 
````
<details><summary>result, 11156 chars</summary>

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
   
... [8656 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/api/routes/{items,login,private,utils}.py
````
<details><summary>result, 10941 chars</summary>

````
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
    66	    return item
    67	
    68	
    69	@router.put("/{id}", resp
... [8441 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/core/*.py
````
<details><summary>result, 6151 chars</summary>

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
... [3651 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/crud.py app/models.py app/utils.py app/main.py
````
<details><summary>result, 13302 chars</summary>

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
... [10802 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; cat frontend/openapi-ts.config.ts scripts/generate-client.sh frontend/src/main.tsx; cat package.json; ls packages packages/*; cat packages/*/package.json; cat backend/pyproject.toml; grep -rn -i 'react email\|react-email\|email-templates' --include=* -I . --exclude-dir=node_modules --exclude-dir=.git --exclude=*.lock | head -30; cat frontend/src/routes/reset-password.tsx | head -60; cat backend/tests/api/routes/test_private.py
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (30.9KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/14f47f09-f94b-465a-ae7a-5ee099e6950f/tool-results/bg35jjuqa.txt

Preview (start and end):
import { defineConfig } from "@hey-api/openapi-ts"

export default defineConfig({
  input: "./openapi.json",
  output: "./src/client",

  plugins: [
    { name: "@hey-api/client-axios", throwOnError: true },
    { name: "@hey-api/typescript", case: "preserve" },
    {
      name: "@hey-api/sdk",
      operations: {
        // NOTE: this doesn't allow tree-shaking
        strategy: "byTags",
        methods: "static",
        containerName: "{{name}}Service",
[… 29KB omitted …]
  token: z.string().catch(""),
})

const formSchema = z
  .object({
    new_password: z
      .string()
      .min(1, { message: "Password is required" })
      .min(8, { message: "Password must be at least 8 characters" }),
    confirm_password: z
      .string()
      .min(1, { message: "Password confirmation is required" }),
  })
  .refine((data) => data.new_password === data.confirm_password, {
    message: "The passwords don't match",
    path: ["confirm_password"],
  })

type FormData = z.infer<typeof formSchema>

export const Route = createFileRoute("/reset-password")({
  component: ResetPassword,
  validateSearch: searchSchema,
  beforeLoad: async ({ search }) => {
    if (isLoggedIn()) {
      throw redirect({ to: "/" })
    }
    if (!search.token) {
      throw redirect({ to: "/login" })
    }
  },
  head: () => ({
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.core.config import settings
from app.models import User


def test_create_user(client: TestClient, db: Session) -> None:
    r = client.post(
        f"{settings.API_V1_STR}/private/users/",
        json={
            "email": "pollo@listo.com",
            "password": "password123",
            "full_name": "Pollo Listo",
        },
    )

    assert r.status_code == 200

    data = r.json()

    user = db.exec(select(User).where(User.id == data["id"])).first()

    assert user
    assert user.email == "pollo@listo.com"
    assert user.full_name == "Pollo Listo"
</persisted-output>
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; sed -n 1,80p frontend/openapi-ts.config.ts; ls packages packages/*; cat packages/*/package.json package.json; cat scripts/generate-client.sh
````
<details><summary>result, 1976 chars</summary>

````
import { defineConfig } from "@hey-api/openapi-ts"

export default defineConfig({
  input: "./openapi.json",
  output: "./src/client",

  plugins: [
    { name: "@hey-api/client-axios", throwOnError: true },
    { name: "@hey-api/typescript", case: "preserve" },
    {
      name: "@hey-api/sdk",
      operations: {
        // NOTE: this doesn't allow tree-shaking
        strategy: "byTags",
        methods: "static",
        containerName: "{{name}}Service",
        methodName: (name: string): string => name.replace(/^[^-]*-/, ""),
      },
    },
  ],
})
packages:
react-email

packages/react-email:
biome.json
emails
package.json
tsconfig.json
ui
{
  "name": "emails",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "build": "email build",
    "dev": "email dev --port 3333",
    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
    "export": "email export --outDir ../../backend/app/email-templates"
  },
  "dependencies": {
    "@react-email/components": "1.0.12",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-email": "6.11.16"
  },
  "devDependencies": {
    "@biomejs/biome": "^2.6.9",
    "@react-email/ui": "6.11.16",
    "@types/react": "^19.3.3",
    "@types/react-dom": "^19.3.0"
  }
}
{
  "name": "fastapi-full-stack-template",
  "private": true,
  "workspaces": [
    "frontend",
    "packages/*"
  ],
  "scripts": {
    "dev": "bun run --filter frontend dev",
    "lint": "bun run --filter frontend lint",
    "test": "bun run --filter frontend test",
    "test:ui": "bun run --filter frontend test:ui",
    "email:dev": "bun run --filter emails dev",
    "email:export": "bun run --filter emails export"
  }
}
#! /usr/bin/env bash

set -e
set -x

cd backend
FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
cd ..
mv openapi.json frontend/
bun run --filter frontend generate-client
bun run lint
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template; grep -rn -i 'react email\|react-email\|email-templates\|changethis\|adminer\|fastapi cloud' --exclude-dir=node_modules --exclude-dir=.git --exclude=*.lock --exclude=release-notes.md --exclude=*.html . | head -50
````
<details><summary>result, 5065 chars</summary>

````
./development.md:70:Adminer, database web administration: <http://localhost:8080>
./development.md:104:Do not store deployment secrets in `.env`. Configure them as described in the [FastAPI Cloud deployment guide](./deployment.md) or the [Docker Compose deployment guide](./deployment-docker-compose.md).
./.github/workflows/guard-dependencies.yml:29:              'packages/react-email/package.json',
./.github/workflows/spec.yml:22:          CODE: "backend compose.yml compose.deploy.yml .github/workflows/deploy.yml .github/workflows/deploy-docker-compose.yml packages/react-email :!*.md"
./.github/workflows/test-docker-compose.yml:24:      - run: docker compose up -d --wait backend adminer
./.github/workflows/deploy.yml:50:      - name: Deploy to FastAPI Cloud
./deployment.md:3:Deploy the project to [FastAPI Cloud](https://fastapicloud.com) with the included GitHub Actions workflow.
./deployment.md:5:## Create the FastAPI Cloud Application
./deployment.md:7:Create an application in FastAPI Cloud and set its [Application Directory](https://fastapicloud.com/docs/builds-and-deployments/application-directory/) to `backend`.
./deployment.md:15:Add these required [environment variables](https://fastapicloud.com/docs/builds-and-deployments/environment-variables/) to the FastAPI Cloud application:
./deployment.md:49:Log in to FastAPI Cloud and configure the [deploy token](https://fastapicloud.com/docs/advanced-features/deploy-tokens/) and application ID as GitHub repository secrets:
./deployment.md:53:uv run fastapi cloud setup-ci --secrets-only --app-id <your-app-id>
./deployment.md:69:Use the same values configured in FastAPI Cloud. For `DATABASE_URL`, use the connection URL from your database provider. The database must be reachable from GitHub-hosted runners so the preparation step can connect to it.
./deployment.md:79:Replace `your-app.fastapicloud.dev` with the URL of your FastAPI Cloud application.
./.pre-commit-config.yaml:16:                backend/app/email-templates/.*
./deployment-docker-compose.md:8:* Configure DNS records pointing to the server for the application domain and any supporting service subdomains you want to expose, such as `fastapi-project.example.com` and `adminer.fastapi-project.example.com`.
./deployment-docker-compose.md:129:Adminer: `https://adminer.fastapi-project.example.com`
./.env:6:SECRET_KEY=changethis
./.env:8:FIRST_SUPERUSER_PASSWORD=changethis
./.env:17:POSTGRES_PASSWORD=changethis
./packages/react-email/tsconfig.json:13:  "ex
... [2565 more characters]
````
</details>

**12. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat app/email-templates/new_account.html | grep -n '{{\|password\|generated' | head; uv run python -c 'import fastapi,emails;print(fastapi.__file__,fastapi.__version__,emails.__file__)' 2>&1 | tail -3; find / -name applications.py -path '*site-packages/fastapi/*' 2>/dev/null | head
````
<details><summary>result, 7246 chars</summary>

````
1:<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html dir="ltr" lang="en"><head><meta name="viewport" content="width=device-width, initial-scale=1.0"/><meta content="text/html; charset=UTF-8" http-equiv="Content-Type"/><meta name="x-apple-disable-message-reformatting"/><title>{{ project_name }} - New account</title></head><body style="background-color:#f4f7f6;margin:0;padding:0"><!--$--><!--html--><!--head--><div style="display:none;overflow:hidden;line-height:1px;opacity:0;max-height:0;max-width:0" data-skip-in-text="true">Your {{ project_name }} account is ready<div> ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿</div></div><!--body--><table border="0" width="100%" cellPadding="0" cellSpacing="0" role="presentation" align="center"><tbody><tr><td style="background-color:#f4f7f6;color:#1e293b;font-family:-apple-system, BlinkMacSystemFont, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif;margin:0;padding:32px 12px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation" style="max-width:560px;background-color:#ffffff;border:1px solid #dce7e5;border-radius:8px;box-sizing:border-box;margin:0 auto;width:100%"><tbody><tr style="width:100%"><td><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody style="width:100%"><tr style="width:100%"><td data-id="__react-email-column" style="padding:40px 36px 32px"><table align="center" width="100%" border="0" cellPadding="0" cellSpacing="0" role="presentation"><tbody><tr><td><hr style="width:32px;border:0;border-top:3px solid #00897b;margin:0 0 16px"/><p style="font-size:13px;line-height:20px;color:#334155;font-weight:700;letter-spacing:1px;margin
... [4746 more characters]
````
</details>

**13. Bash** 
````
cd /work/full-stack-fastapi-template; git status --short; cat .github/workflows/deploy*.yml; grep -n 'compose\|prestart\|alembic' deployment-docker-compose.md deployment.md development.md | head -40; grep -rn 'private\|PrivateService' frontend/tests frontend/src --include=*.ts* -i | grep -v client/ | head; grep -n 'password' frontend/src/components/Admin/AddUser.tsx | head -20
cd backend; PYTHONDONTWRITEBYTECODE=1 FASTAPI_ENV=development uv run --no-sync python - <<'E' 2>&1 | grep -v Warn
import time
from app.utils import generate_new_account_email
from app.crud import DUMMY_HASH
from app.core.security import verify_password
h=generate_new_account_email("a@b.com","a@b.com","pass<word>&amp;123").html_content
i=h.find('Password</span>'); print(h[i:i+260])
t=time.time(); print(verify_password("x",DUMMY_HASH), time.time()-t)
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.main import app
c=TestClient(app)
with patch("app.crud.get_user_by_email",return_value=None):
    r=c.post("/api/v1/password-recovery/a@b.com",headers={"Origin":"https://evil.example"})
print(r.status_code,dict(r.headers))
E
cd ..; git status --short
````
<details><summary>result, 7059 chars</summary>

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
... [4559 more characters]
````
</details>

The code is read and two points are checked by running it (special characters in the emailed password, and a cross-origin request). Now writing the verdicts.


**14. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/j.py <<'E'
import json
T="true";F="false"
U="backend/app/api/routes/users.py"; I="backend/app/api/routes/items.py"; L="backend/app/api/routes/login.py"
M="backend/app/models.py"; C="backend/app/core/config.py"; X="backend/app/utils.py"
v={
1:(T,f"{U}:217-230 signup only creates the account; no send_email call."),
2:(T,"backend/app/api/routes/utils.py:29-31 returns True without sign-in and without touching database or email."),
3:(T,f"{U}:132-137 (create, 400) and {U}:274-279 (update, 409) refuse an address another account has."),
4:(T,f"{I}:62 sets owner_id to the caller; ItemCreate and ItemUpdate ({M}:144-151) have no owner field."),
5:(T,f"{U}:253-282 update_user has no restriction on the target being an administrator."),
6:(T,f"{M}:108-110 UserUpdateMe has only full_name and email, so is_superuser and is_active are ignored ({U}:152-171)."),
7:(T,"backend/app/core/db.py:115-124 creates the account only if no account has that address; otherwise nothing changes."),
8:(T,f"{X}:267 link is FRONTEND_HOST/reset-password?token=...; {C}:57 48 hours; compose.deploy.yml:50 sets FRONTEND_HOST to the domain."),
9:(T,f"{C}:22 and backend/app/main.py:35 mount all API routes under /api/v1."),
10:(T,f"{M}:82 unique=True; unique index in alembic/versions/e2412789c190_initialize_models.py:33; lookup is an exact match (crud.py:35)."),
11:(T,f"{X}:250-251 hands the mail to the server, so an arrived mail shows sending works. The reverse does not hold: a failed send is only logged and the endpoint still answers 'Test email sent' (routes/utils.py:21-26)."),
12:(F,f"{X}:223-224 renders with jinja2 Template without autoescaping, and backend/app/email-templates/new_account.html puts {{{{ password }}}} raw into HTML. A password with markup characters is not shown as typed: 'pass<word>&amp;123' is inserted unchanged, so a mail reader would treat <word> as a tag and &amp; as &. Ordinary passwords, the address and the link are sent as stated ({U}:140-148)."),
13:(T,f"{U}:117 and {I}:25,34 order by created_at descending; it is set at creation ({M}:122,157)."),
14:(T,f"{C}:53-54 uses PROJECT_NAME when EMAILS_FROM_NAME is empty. Note: compose.yml:55-67 does not pass EMAILS_FROM_NAME to the backend, so on Docker Compose another name can't be set without editing that file."),
15:(T,f"{U}:103-149, 233-303: list, read, create, change and delete of other accounts require an administrator. (In development mode routes/private.py also creates accounts.)"),
16:(F,"backend/app/main.py:27-33 only sets CORS headers. A page from any other address can still send requests that need no preflight, and the server carries them out: POST /api/v1/password-recovery/{email} (routes/login.py:53-74) with a foreign Origin answered 200 in a test (account lookup mocked as absent), so for a real account it would send the mail. The page can't read the answer, and calls needing an Authorization header or JSON body are blocked."),
17:(T,f"{U}:228-229 with defaults {M}:83-
... [4633 more characters]
````
<details><summary>result, 36 chars</summary>

````
48 Counter({'true': 46, 'false': 2})
````
</details>

I checked all 48 statements: 46 are true, 2 are false and none are unclear. The results are in `/work/handoff/judge.json`.

**False**
- **12, password in the new-account email:** it isn't always shown as typed. The template inserts it into the HTML without escaping (`backend/app/utils.py:223-224`), so in `pass<word>&amp;123` a mail reader would treat `<word>` as a tag and `&amp;` as `&`.
- **16, web pages from another address:** the CORS settings stop such a page reading answers, but not sending simple requests (`backend/app/main.py:27-33`). A request for a password reset with a foreign origin was answered 200, so for a real account it would send the email. If the sentence only means that such pages can't read answers or act as a signed-in user, the code does that, and the wording should say so.

**Wrong level**
- **44, redirecting plain HTTP:** a user would notice if this broke, so it is a rule for `product/operation/setup.md`, not a constraint.

**Problems I saw that these statements don't cover**
- **Reading other people's items:** any signed-in user can read any item if they have its ID, because `backend/app/api/routes/items.py:44-52` has no owner check. Please look at this first.
- **Item count:** an ordinary user's list reports the count of everybody's items (`items.py:29-30`).
- **Test email:** the server answers "Test email sent" even if sending failed.
- **Sender name on Docker Compose:** `compose.yml` doesn't pass `EMAILS_FROM_NAME` to the server, so operators can't change it without editing that file.

I changed no tracked files. Running the two checks with `uv` did install packages into the local `.venv`.
