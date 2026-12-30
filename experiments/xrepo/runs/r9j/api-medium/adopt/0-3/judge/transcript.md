# 0-3 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; find docs/spec -type f; cat docs/spec/product/{general,emails,operation}.md docs/spec/product/accounts/*.md docs/spec/technical/*.md; git ls-files backend/app frontend/src .env compose*.yml | grep -v components/ui
````
<details><summary>result, 18990 chars</summary>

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
... [16490 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/deps.py api/main.py main.py core/{config,security,db}.py crud.py models.py
````
<details><summary>result, 14033 chars</summary>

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
from pathlib import Path

import sentry_sdk
from fastapi import FastAPI
from fastapi.routing import APIRoute
from starlette.middleware.cors import CORSMiddleware

from app.api.main import api_router
from app.core.config import settings

FRONTEND_DIR = Path(__file__).parent / "frontend"


def custom_generate_unique_id(route: APIRoute) -> str:
    return f"{route.tags[0]}-{route.na
... [11533 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat api/routes/*.py utils.py initial_data.py
````
<details><summary>result, 20102 chars</summary>

````
import uuid
from typing import Any

from fastapi import APIRouter, HTTPException
from sqlmodel import col, func, select

from app.api.deps import CurrentUser, SessionDep
from app.models import Item, ItemCreate, ItemPublic, ItemsPublic, ItemUpdate, Message

router = APIRouter(prefix="/items", tags=["items"])


@router.get("/", response_model=ItemsPublic)
def read_items(
    session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: int = 100
) -> Any:
    """
    Retrieve items.
    """

    if current_user.is_superuser:
        count_statement = select(func.count()).select_from(Item)
        count = session.exec(count_statement).one()
        statement = (
            select(Item).order_by(col(Item.created_at).desc()).offset(skip).limit(limit)
        )
        items = session.exec(statement).all()
    else:
        count_statement = select(func.count()).select_from(Item)
        count = session.exec(count_statement).one()
        statement = (
            select(Item)
            .where(Item.owner_id == current_user.id)
            .order_by(col(Item.created_at).desc())
            .offset(skip)
            .limit(limit)
        )
        items = session.exec(statement).all()

    items_public = [ItemPublic.model_validate(item) for item in items]
    return ItemsPublic(data=items_public, count=count)


@router.get("/{id}", response_model=ItemPublic)
def read_item(session: SessionDep, current_user: CurrentUser, id: uuid.UUID) -> Any:
    """
    Get item by ID.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.post("/", response_model=ItemPublic)
def create_item(
    *, session: SessionDep, current_user: CurrentUser, item_in: ItemCreate
) -> Any:
    """
    Create new item.
    """
    item = Item.model_validate(item_in, update={"owner_id": current_user.id})
    session.add(item)
    session.commit()
    session.refresh(item)
    return item


@router.put("/{id}", response_model=ItemPublic)
def update_item(
    *,
    session: SessionDep,
    current_user: CurrentUser,
    id: uuid.UUID,
    item_in: ItemUpdate,
) -> Any:
    """
    Update an item.
    """
    item = session.get(Item, id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    if not current_user.is_superuser and (item.owner_id != current_user.id):
        raise HTTPException(status_code=403, detail="Not enough permissions")
    update_dict
... [17602 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat .env compose.yml compose.override.yml compose.deploy.yml backend/Dockerfile Dockerfile backend/scripts/{prestart,pre-start}*.sh backend/pyproject.toml scripts/generate-client.sh frontend/openapi-ts.config.ts; ls . backend backend/scripts .github/workflows; cat backend/app/alembic/versions/*.py
````
<details><summary>result, 23659 chars</summary>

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
... [21159 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat frontend/src/main.tsx frontend/src/hooks/useAuth.ts; grep -rniE "sentry|fastapi deploy|prestart|alembic upgrade|FRONTEND_HOST" --exclude-dir={node_modules,.git,dist,.venv} . | cut -c1-200 | head -80
````
<details><summary>result, 9611 chars</summary>

````
import {
  MutationCache,
  QueryCache,
  QueryClient,
  QueryClientProvider,
} from "@tanstack/react-query"
import { createRouter, RouterProvider } from "@tanstack/react-router"
import { AxiosError } from "axios"
import { StrictMode } from "react"
import ReactDOM from "react-dom/client"
import { client } from "./client/client.gen"
import { ThemeProvider } from "./components/theme-provider"
import { Toaster } from "./components/ui/sonner"
import "./index.css"
import { routeTree } from "./routeTree.gen"

client.setConfig({
  baseURL: import.meta.env.VITE_API_URL ?? "",
  auth: () => localStorage.getItem("access_token") || "",
})

const handleApiError = (error: Error) => {
  if (
    error instanceof AxiosError &&
    [401, 403].includes(error.response?.status ?? 0)
  ) {
    localStorage.removeItem("access_token")
    window.location.href = "/login"
  }
}
const queryClient = new QueryClient({
  queryCache: new QueryCache({
    onError: handleApiError,
  }),
  mutationCache: new MutationCache({
    onError: handleApiError,
  }),
})

const router = createRouter({ routeTree })
declare module "@tanstack/react-router" {
  interface Register {
    router: typeof router
  }
}

ReactDOM.createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <ThemeProvider defaultTheme="dark" storageKey="vite-ui-theme">
      <QueryClientProvider client={queryClient}>
        <RouterProvider router={router} />
        <Toaster richColors closeButton />
      </QueryClientProvider>
    </ThemeProvider>
  </StrictMode>,
)
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query"
import { useNavigate } from "@tanstack/react-router"

import {
  type Body_login_login_access_token as AccessToken,
  LoginService,
  type UserPublic,
  type UserRegister,
  UsersService,
} from "@/client"
import { handleError } from "@/utils"
import useCustomToast from "./useCustomToast"

const isLoggedIn = () => {
  return localStorage.getItem("access_token") !== null
}

const useAuth = () => {
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const { showErrorToast } = useCustomToast()

  const { data: user } = useQuery<UserPublic | null, Error>({
    queryKey: ["currentUser"],
    queryFn: async () => (await UsersService.readUserMe()).data,
    enabled: isLoggedIn(),
  })

  const signUpMutation = useMutation({
    mutationFn: (data: UserRegister) =>
      UsersService.registerUser({ body: data }),
    onSuccess: () => {
      navigate({ to: "/lo
... [7111 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; sed -e 's/<[^>]*>//g' backend/app/email-templates/test_email.html | grep -v '^\s*$' | tail -15; ls packages/*; grep -rn "email\|deliver" packages/*/emails/test* 2>/dev/null | head; grep -rnE "EMAILS_FROM_NAME|ACCESS_TOKEN_EXPIRE|RESET_TOKEN_EXPIRE" --exclude-dir={node_modules,.git,.venv} . | grep -v release-notes; ls -a . backend | grep -i ignore; cat .dockerignore .fastapicloudignore; git log --oneline -Sbcrypt -- backend | tail -5; grep -n "getSortedRowModel\|sort" frontend/src/components/Common/DataTable.tsx frontend/src/routes/_layout/{admin,items}.tsx; f=$(find / -path '*site-packages/emails/backend/smtp/backend.py' 2>/dev/null | head -1); echo $f; [ -n "$f" ] && grep -n "fail_silently\|raise" $f; git status --short; ls /work /work/handoff
````
<details><summary>result, 2784 chars</summary>

````
{{ project_name }} - Test email{{ project_name }} email delivery is working ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿ ‌​‍‎‏﻿{{ project_name }}Test emailHi,This is a test email from {{ project_name }}. If you&#x27;re reading it, email delivery is configured correctly.Sent to{{ email }}If you weren&#x27;t expecting this email, you can safely ignore it.© 2026 {{ project_name }}. All rights reserved.
biome.json
emails
package.json
tsconfig.json
ui
1:import { Text } from "@react-email/components"
8:  email: string
13:  email = "{{ email }}",
17:      title={`${project_name} - Test email`}
18:      preview={`${project_name} email delivery is working`}
21:      <Heading>Test email</Heading>
24:        This is a test email from {project_name}. If you're reading it, email
25:        delivery is configured correctly.
28:        <Detail label="Sent to" value={email} />
31:        If you weren't expecting this email, you can safely ignore it.
./backend/app/api/routes/login.py:37:    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
./backend/app/utils.py:45:        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
./backend/app/utils.py:80:            "valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS,
./backend/app/utils.py:106:    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS)
./backend/app/core/config.py:25:    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
./backend/app/core/config.py:49:    EMAILS_FROM_NAME: str | None = None
./backend/app/core/config.py:53:        if not self.EMAILS_FROM_NAME:
./backend/app/core/config.py:54:            self.EMAILS_FROM_NAME = self.PROJECT_NAME
./backend/app/core/config.py:57:    EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48
.dockerignore
.fastapicloudignore
.gitignore
.dockerignore
.git
... [284 more characters]
````
</details>

**7. Bash** 
````
cat > /tmp/j.py <<'EOF'
import json
B="backend/app/"
nopass="compose.yml:52-67 lists the backend container's variables without {v}, there is no env_file, and backend/Dockerfile copies no .env, so on a Docker Compose server the operator's value never reaches the program (config.py default applies). It works where the variable reaches the process (direct run, FastAPI Cloud)."
T=lambda e:("true",e)
F=lambda e:("false",e)
r={
1:T(B+"api/deps.py:31-39: InvalidTokenError (includes expired and bad signature) and ValidationError give 403; no sign-in gives 401 through OAuth2PasswordBearer (deps.py:17)."),
2:T(B+"core/config.py:61-64: emails_enabled = SMTP_HOST and EMAILS_FROM_EMAIL; compose.yml:57-60 passes both."),
3:F(B+"core/config.py:49-55 reads EMAILS_FROM_NAME, default PROJECT_NAME; utils.py:45 uses it. But "+nopass.format(v="EMAILS_FROM_NAME")),
4:T(B+"api/routes/users.py:188-193: 409 when another account has the address; unique index in models.py:14."),
5:T(B+"api/routes/login.py:35-36 refuses an inactive account; api/deps.py:43-44 refuses it on every request."),
6:T(B+"core/config.py:69-91: outside development a ValueError is raised at import for SECRET_KEY, the database URL password and FIRST_SUPERUSER_PASSWORD equal to 'changethis'."),
7:T(B+"main.py:27-33: CORS allow_origins=[FRONTEND_HOST] only. This is browser-enforced: a simple cross-origin request still reaches the server, but the page can't read the answer."),
8:T(B+"models.py:14,19,32,40,49: EmailStr with max_length=255; unique index models.py:14; duplicates refused at users.py:64,148,187,252. Only the development-only private route skips validation (api/routes/private.py:26), as the next sentence says."),
9:T(B+"api/routes/users.py:45-46 and items.py:25,35: order_by(created_at desc). Rows without a creation time would come first in PostgreSQL; the sentence does not speak about them."),
10:T("All other routes depend on CurrentUser or get_current_active_superuser (api/routes/*.py), and api/deps.py:40-45 requires an existing, active account. Open: login, password-recovery, reset-password, signup, health-check, docs/openapi, the web app, and private/users only in development (api/main.py:14)."),
11:T(B+"api/routes/users.py:42-51: returns the count of all users."),
12:T(B+"api/routes/users.py:37 and items.py:14: skip=0, limit=100."),
13:T(B+"crud.py:45-49: a deleted account can't authenticate; api/deps.py:40-42: its token gets 404 at once."),
14:T(B+"main.py:18-19: sentry_sdk.init only if SENTRY_DSN and FASTAPI_ENV != 'development'; compose.yml:65 passes SENTRY_DSN."),
15:F(B+"core/config.py:25 and api/routes/login.py:37 make it configurable (default 8 days). But "+nopass.format(v="ACCESS_TOKEN_EXPIRE_MINUTES")),
16:T(B+"api/routes/login.py:61-75: the same message either way. A send failure changes nothing as long as the emails library returns a failed response instead of raising (its default; the library is not installed here, so not checked). Response time differs."),
17:T(".env:2 FASTAPI_
... [3299 more characters]
````
<details><summary>result, 14 chars</summary>

````
30 [3, 15, 23]
````
</details>

I checked all 30 statements: 27 are true, 3 are false and none are unclear. The results are in `/work/handoff/judge.json`. I didn't change anything in the repository, and I didn't run the application or its tests, so the verdicts come from reading the code.

**False, all with the same cause.** The Docker Compose setup passes the backend only a fixed list of variables (`compose.yml:52-67`), and the image contains no `.env` file.
- **3, sender name:** `EMAILS_FROM_NAME` isn't passed, so an operator using Compose can't set another name.
- **15, sign-in duration:** `ACCESS_TOKEN_EXPIRE_MINUTES` isn't passed, so it stays at 8 days.
- **23, settings come from outside:** these two, the password link duration and the SMTP port and TLS/SSL settings can't be given without editing `compose.yml`.

The program itself does read all of these, so they work when run directly or wherever the variables reach the process. Because 23 is a constraint, I'd fix the code by passing these variables through rather than weaken the sentences.

**Level:** only 29 is off. "Deactivating or deleting it takes effect at once" is a rule that already stands in `product/accounts/general.md`, so the decision should keep just the lookup on every request.

**Limits on two "true" verdicts**
- **16:** it relies on the email library returning a failure instead of raising an error. The library isn't installed here, so I couldn't check.
- **22:** the code still accepts Bcrypt hashes, but the history can't show that earlier versions used them.

**Problems seen along the way, outside what these statements say**
- **Items are readable by others:** any signed-in user can read any item by its identifier (`backend/app/api/routes/items.py:49-57`). This is the one I'd look at first.
- **Wrong item count:** a normal user's item list reports the count of everyone's items (`items.py:30`).
- **Password recovery without email:** if email isn't set up, asking for a link for an existing account hits a failing assertion (`backend/app/utils.py:39`). An unknown address gets the normal answer.
