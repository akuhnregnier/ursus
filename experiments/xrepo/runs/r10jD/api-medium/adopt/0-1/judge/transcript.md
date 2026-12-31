# 0-1 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; git ls-files | grep -v -E '^(img|docs/spec)' | head -250
````
<details><summary>result, 14109 chars</summary>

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
... [11609 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec; for f in product/* technical/*; do echo "=== $f"; cat $f; done
````
<details><summary>result, 8148 chars</summary>

````
=== product/accounts.md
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

A new address takes effect at once, without confirmation and without asking for the password.
An address that belongs to another account is refused.

### Changing the own password needs the current one

The new password must differ from the current one.

### A forgotten password is reset by a link sent by email

The link leads to the configured app address and works for 48 hours by default.
It no longer resets that account once the account's email address has changed.
A deactivated account can't use it.
When email is set up, asking for a link gets the same answer whether or not the address has an account.

### Users who aren't admins can delete their account

Their items are deleted with it, for good.
Admins can't delete their own account.
=== product/administration.md
# Account administration

## Goals

As an admin I want to manage who has an account and what they may do, so that only the right people use the product.

## Rules

### Admins create accounts

An admin sets the address, password and name, and whether the account is active and an admin.
An address that already has an account is refused.

### A new user gets their password by email

When email is set up, an account created by an admin is sent an email with its address, its password and a link to the app.

### Admin
... [5648 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n api/deps.py api/main.py api/routes/{login,users,items,private,utils}.py
````
<details><summary>result, 22098 chars</summary>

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
   
... [19598 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/{main,models,crud,utils,initial_data}.py app/core/*.py scripts/prestart.sh; cat -n app/alembic/versions/fe56*.py; cat Dockerfile; grep -n -A3 'fastapi\|pyjwt\|pwdlib' pyproject.toml | head -40
````
<details><summary>result, 23418 chars</summary>

````
     1	from pathlib import Path
     2	
     3	import sentry_sdk
     4	from fastapi import FastAPI
     5	from fastapi.routing import APIRoute
     6	from starlette.middleware.cors import CORSMiddleware
     7	
     8	from app.api.main import api_router
     9	from app.core.config import settings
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
    37	import uuid
    38	from datetime import UTC, datetime
    39	
    40	from pydantic import EmailStr
    41	from sqlmodel import Field, Relationship, SQLModel
    42	
    43	
    44	def get_datetime_utc() -> datetime:
    45	    return datetime.now(UTC)
    46	
    47	
    48	# Shared properties
    49	class UserBase(SQLModel):
    50	    email: EmailStr = Field(unique=True, index=True, max_length=255)
    51	    is_active: bool = True
    52	    is_superuser: bool = False
    53	    full_name: str | None = Field(default=None, max_length=255)
    54	
    55	
    56	# Properties to receive via API on creation
    57	class UserCreate(UserBase):
    58	    password: str = Field(min_length=8, max_length=128)
    59	
    60	
    61	class UserRegister(SQLModel):
    62	    email: EmailStr = Field(max_length=255)
    63	    password: str = Field(min_length=8, max_length=128)
    64	    full_name: str | None = Field(default=None, max_length=255)
    65	
    66	
    67	# Properties to receive via API on update, all are optional
    68	class UserUpdate(SQLModel):
    69	    email: EmailStr | None = Field(default=None, max_length=255)
    70	    is_active: bool | None = None
    71	    is_superuser: bool | None = None
    72	    full_name: str | None = Field(default=None, max
... [20918 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n compose.yml compose.deploy.yml compose.override.yml .env; cat packages/react-email/package.json; cat -n .pre-commit-config.yaml
````
<details><summary>result, 14105 chars</summary>

````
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
    49	  backend:
    50	    image: backend:latest
    51	    depends_on:
    52	      db:
    53	        condition: service_healthy
    54	        restart: true
    55	    environment:
    56	      PROJECT_NAME: ${PROJECT_NAME:?Variable not set}
    57	      SECRET_KEY: ${SECRET_KEY:?Variable not set}
    58	      FIRST_SUPERUSER: ${FIRST_SUPERUSER:?Variable not set}
    59	      FIRST_SUPERUSER_PASSWORD: ${FIRST_SUPERUSER_PASSWORD:?Variable not set}
    60	      SMTP_HOST: ${SMTP_HOST}
    61	      SMTP_USER: ${SMTP_USER:-}
    62	      SMTP_PASSWORD: ${SMTP_PASSWORD:-}
    63	      EMAILS_FROM_EMAIL
... [11605 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; git log --oneline | head -5; git log --format='%h %ad %s' --date=short -8 -- backend/app/email-templates packages/react-email; grep -rn 'prestart\|initial_data' --exclude-dir=node_modules --exclude=release-notes.md . | grep -v '^./.git/'; cat .fastapicloudignore .dockerignore; cat .github/workflows/deploy.yml | sed -n '/steps/,$p'; grep -A1 -E '^name = "(fastapi|fastapi-cli|bcrypt|pwdlib|emails|pyjwt)"$' uv.lock; ls -d .venv; find / -name deps.py -path '*fastapi_cli*' 2>/dev/null | head -2; find / -type d \( -name fastapi -o -name fastapi_cli \) -path '*site-packages*' 2>/dev/null | head; grep -rn 'count\|limit\|test-email\|testEmail' frontend/src/routes frontend/src/components/{Common,Admin,Items} | head -40; head -c 600 backend/app/email-templates/test_email.html
````
<details><summary>result, 5956 chars</summary>

````
65519c4 x
67b5e82 Add the first spec for the server
0d9d076 Set up ursus spec and its CI check
7a48de7 Start
7a48de7 2026-12-30 Start
grep: ./.git/index: binary file matches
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
./backend/scripts/prestart.sh:10:python app/initial_data.py
./backend/README.md:22:$ uv run bash scripts/prestart.sh
./backend/README.md:45:$ docker compose run --rm backend bash scripts/prestart.sh
./backend/README.md:119:and comment the line in the file `scripts/prestart.sh` that contains:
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
          # Override frontend/.env so the deplo
... [3456 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; cat packages/react-email/emails/*.tsx packages/react-email/ui/Layout.tsx; for f in backend/app/email-templates/*.html; do echo "== $f"; sed -e 's/<[^>]*>/\n/g' $f | grep -v '^\s*$' | grep -v '͏'; grep -o 'href="[^"]*"' $f; done; cat frontend/src/components/Common/DataTable.tsx | sed -n 30,200p; which bun node; ls node_modules packages/react-email/node_modules 2>/dev/null | head -3; for d in /root/.cache/uv/archive-v0/*/lib/python*/site-packages; do ls -d $d/fastapi-*.dist-info $d/fastapi_cli* $d/fastapi_cloud_cli* 2>/dev/null; grep -rn 'TIMEOUT_KEEP_ALIVE\|timeout.keep.alive' $d/fastapi_cli 2>/dev/null; done
````
<details><summary>result (error), 10039 chars</summary>

````
Exit code 2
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
      <Head
... [7539 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template/frontend/src; cat routes/_layout/items.tsx; grep -rnE '\bcount\b|\.count' --exclude-dir=client --exclude-dir=ui . ; sed -n 20,70p components/Common/DataTable.tsx
````
<details><summary>result, 3209 chars</summary>

````
import { useSuspenseQuery } from "@tanstack/react-query"
import { createFileRoute } from "@tanstack/react-router"
import { Search } from "lucide-react"
import { Suspense } from "react"

import { ItemsService } from "@/client"
import { DataTable } from "@/components/Common/DataTable"
import AddItem from "@/components/Items/AddItem"
import { columns } from "@/components/Items/columns"
import PendingItems from "@/components/Pending/PendingItems"

function getItemsQueryOptions() {
  return {
    queryFn: async () =>
      (await ItemsService.readItems({ query: { skip: 0, limit: 100 } })).data,
    queryKey: ["items"],
  }
}

export const Route = createFileRoute("/_layout/items")({
  component: Items,
  head: () => ({
    meta: [
      {
        title: "Items - FastAPI Template",
      },
    ],
  }),
})

function ItemsTableContent() {
  const { data: items } = useSuspenseQuery(getItemsQueryOptions())

  if (items.data.length === 0) {
    return (
      <div className="flex flex-col items-center justify-center text-center py-12">
        <div className="rounded-full bg-muted p-4 mb-4">
          <Search className="h-8 w-8 text-muted-foreground" />
        </div>
        <h3 className="text-lg font-semibold">You don't have any items yet</h3>
        <p className="text-muted-foreground">Add a new item to get started</p>
      </div>
    )
  }

  return <DataTable columns={columns} data={items.data} />
}

function ItemsTable() {
  return (
    <Suspense fallback={<PendingItems />}>
      <ItemsTableContent />
    </Suspense>
  )
}

function Items() {
  return (
    <div className="flex flex-col gap-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold tracking-tight">Items</h1>
          <p className="text-muted-foreground">Create and manage your items</p>
        </div>
        <AddItem />
      </div>
      <ItemsTable />
    </div>
  )
}
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select"
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from "@/components/ui/table"

const dataTableFeatures = tableFeatures({
  rowPaginationFeature,
  paginatedRowModel: createPaginatedRowModel(),
})

export type DataTableFeatures = typeof dataTableFeatures

interface DataTableProps<TData extends RowData> {
  columns: ColumnDef<DataTableFeatures, TData>[]
  data: TData[]
}

export function DataTable<TData extends RowData>({
  columns,
  
... [709 more characters]
````
</details>

The web app, which calls these endpoints, matters for at least one statement: the item list ignores the server's total. I'm writing up the verdicts now.


**9. Bash** 
````
mkdir -p /work/handoff; cd /work/handoff; cat > /tmp/j.py <<'EOF'
import json
B="backend/app/"
R=B+"api/routes/"
S=[
(1,"true",R+"users.py:28-52 (create_user, admin only) takes UserCreate; "+B+"models.py:49-58 has email, password, full_name, is_active, is_superuser; crud.py:12-19 stores them."),
(2,"true",B+"api/deps.py:16-27: protected routes depend on OAuth2PasswordBearer, which answers 401 without a bearer token in the locked FastAPI 0.165.0 (uv.lock)."),
(3,"true",R+"users.py:146-151: signup answers 400 'The user with this email already exists in the system'."),
(4,"true",B+"main.py:18-19: sentry_sdk.init only if SENTRY_DSN is set and FASTAPI_ENV != 'development'."),
(5,"true","Without sign-in: signup ("+R+"users.py:141-154), access-token ("+R+"login.py:23-42), password-recovery/{email} (login.py:53-74), reset-password (login.py:77-97)."),
(6,"true",B+"core/db.py:24-33 creates the admin only if no user has FIRST_SUPERUSER as address and otherwise changes nothing; run by backend/scripts/prestart.sh:10."),
(7,"true",B+"core/config.py:37-41 sets EMAILS_FROM_NAME to PROJECT_NAME when empty; utils.py:41 uses it as sender name."),
(8,"true",B+"main.py:21-36: docs at FastAPI's default /docs and /redoc and the web app via app.frontend, none with auth or an environment switch; health check ("+R+"utils.py:29-31) has none."),
(9,"true",R+"users.py:152-153 builds UserCreate from UserRegister, which has no flags (models.py:61-64), so defaults is_active=True, is_superuser=False apply (models.py:51-52)."),
(10,"true",B+"models.py:95-97: UserPublic has neither password nor hashed_password; routes returning account data use UserPublic/UsersPublic. The new-account email does contain the password, but it is not returned account data."),
(11,"true",R+"login.py:35-36 refuses an inactive sign-in; "+B+"api/deps.py:44-45 refuses existing tokens of inactive users."),
(12,"true",R+"utils.py:11-26 sends to the email_to parameter. Admin only; the web app has no screen for it, so it is used through the API."),
(13,"true",B+"api/main.py:13-14 includes the private router only when FASTAPI_ENV == 'development'."),
(14,"true",R+"users.py:76-95: PATCH /users/me saves the new address at once, with no password and no confirmation."),
(15,"false","The API does return the total to an admin ("+R+"items.py:21-28, count), but the web app, which calls it, never reads count: frontend/src/routes/_layout/items.tsx:15 fetches at most 100 items and passes only items.data; frontend/src/components/Common/DataTable.tsx shows data.length as 'of N entries', and only when there is more than one page. An admin with 250 items is told 100; with one page no number is shown. If the sentence means only the API, it would be true. Separately: items.py:30-31 also gives non-admins the count of ALL items, not of their own."),
(16,"true",R+"utils.py:21-26 always answers 'Test email sent' after send_email, which only logs the SMTP response ("+B+"utils.py:52-53)."),
(17,"true",B+"utils.py:69 links to FRONTEN
... [4781 more characters]
````
<details><summary>result, 112 chars</summary>

````
48 True Counter({'true': 46, 'false': 1, 'unclear': 1})
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

I checked all 48 statements: 46 are true, 1 is false and 1 is unclear. I judged all of them to be on the right level. The results are in `/work/handoff/judge.json`, and the repository is unchanged. I checked by reading the code; I didn't run the app or its tests.

**False: #15, "For an admin the list also says how many items there are in total."**
- The API returns the correct total to an admin (`backend/app/api/routes/items.py:21-28`), but the web app never reads it.
- The items page fetches at most 100 items (`frontend/src/routes/_layout/items.tsx:15`) and shows the number it received as the total. With 250 items, an admin sees "of 100 entries".
- When everything fits on one page, no number is shown.
- If you meant the sentence to cover only the API, it would be true.

**Unclear: #41, "The exported files are not edited by hand."** This is a working practice. The export script and a formatter exclusion fit it, but nothing in the code shows or enforces it.

**Problems found along the way**, which don't change those statements' verdicts:
- **Item count leak:** users who aren't admins get the count of everyone's items, not just their own (`items.py:30-31`). This is the one I'd fix first.
- **Password minimum:** when an admin changes a password, there is no 8-character minimum (`backend/app/models.py:73`). The heading "A password has 8 to 128 characters" therefore doesn't hold there.
- **Email not configured:** asking for a reset link for an existing account, or sending a test email, fails with a server error.
- **Old bcrypt accounts:** the locked bcrypt 5.0.0 rejects passwords over 72 bytes, which could lock out such an account. I haven't tested this.
- **Adminer:** the Docker Compose deployment also exposes this database tool, which has its own login, outside the app's sign-in.
