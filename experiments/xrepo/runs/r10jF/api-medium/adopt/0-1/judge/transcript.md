# 0-1 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md docs/spec/product/general.md docs/spec/product/*/*.md docs/spec/technical/*.md; git ls-files | grep -vE '^frontend/(src/components/ui|public)' 
````
<details><summary>result, 22330 chars</summary>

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
... [19830 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n api/deps.py api/main.py api/routes/*.py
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

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend; cat -n app/crud.py app/models.py app/utils.py app/core/*.py app/main.py app/initial_data.py scripts/prestart.sh
````
<details><summary>result, 20218 chars</summary>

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
... [17718 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n compose.yml compose.deploy.yml compose.override.yml .env .gitignore backend/Dockerfile; cat -n backend/app/alembic/versions/*.py backend/app/alembic/env.py
````
<details><summary>result, 27376 chars</summary>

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
... [24876 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n packages/react-email/package.json packages/react-email/emails/*.tsx .pre-commit-config.yaml; cat backend/app/email-templates/*.html | head -c 5000; grep -n "email\|react" package.json .github/workflows/pre-commit.yml .gitattributes; git log --oneline | head; git status --short
````
<details><summary>result, 13793 chars</summary>

````
     1	{
     2	  "name": "emails",
     3	  "version": "0.1.0",
     4	  "private": true,
     5	  "scripts": {
     6	    "build": "email build",
     7	    "dev": "email dev --port 3333",
     8	    "lint": "biome check --write --unsafe --no-errors-on-unmatched --files-ignore-unknown=true ./",
     9	    "export": "email export --outDir ../../backend/app/email-templates"
    10	  },
    11	  "dependencies": {
    12	    "@react-email/components": "1.0.12",
    13	    "react": "^19.3.1",
    14	    "react-dom": "^19.3.1",
    15	    "react-email": "6.11.16"
    16	  },
    17	  "devDependencies": {
    18	    "@biomejs/biome": "^2.6.9",
    19	    "@react-email/ui": "6.11.16",
    20	    "@types/react": "^19.3.3",
    21	    "@types/react-dom": "^19.3.0"
    22	  }
    23	}
    24	import { Text } from "@react-email/components"
    25	import { LinkButton } from "../ui/Button"
    26	import { Callout, Detail } from "../ui/Callout"
    27	import { Heading } from "../ui/Heading"
    28	import { Layout } from "../ui/Layout"
    29	import { Link } from "../ui/Link"
    30	
    31	type NewAccountProps = {
    32	  project_name: string
    33	  username: string
    34	  password: string
    35	  link: string
    36	}
    37	
    38	export default function NewAccount({
    39	  project_name = "{{ project_name }}",
    40	  username = "{{ username }}",
    41	  password = "{{ password }}",
    42	  link = "{{ link }}",
    43	}: NewAccountProps) {
    44	  return (
    45	    <Layout
    46	      title={`${project_name} - New account`}
    47	      preview={`Your ${project_name} account is ready`}
    48	      project_name={project_name}
    49	    >
    50	      <Heading>Welcome to {project_name}!</Heading>
    51	      <Text style={bodyTextStyle}>Hi,</Text>
    52	      <Text style={bodyTextStyle}>
    53	        Your account has been successfully created and is ready to use. These
    54	        are your credentials:
    55	      </Text>
    56	      <Callout>
    57	        <Detail label="Username" value={username} />
    58	        <Detail label="Password" value={password} />
    59	      </Callout>
    60	      <Text style={bodyTextStyle}>
    61	        Get started by signing in to your dashboard:
    62	      </Text>
    63	      <LinkButton href={link}>Go to Dashboard</LinkButton>
    64	      <Text style={supportingTextStyle}>
    65	        Or copy and paste this link into your browser:
    66	        <br />
    67	        <Link href={link}>{link}</Link
... [11293 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; for f in backend/app/email-templates/*.html; do echo "== $f"; grep -o '{{[^}]*}}' $f | sort | uniq -c; sed 's/<div style="display:none.*<!--body-->//;s/<[^>]*>/ /g' $f | tr -s ' '; echo; done; grep -rn "prestart\|compose.deploy\|secrets\." --include=*.yml --include=*.toml --include=*.md --include=*.sh --include=Dockerfile . 2>/dev/null | grep -v node_modules | grep -v release-notes; cat packages/react-email/ui/Layout.tsx; grep -rn "api/v1\|VITE_API_URL" frontend/src --include=*.ts* | head; ls -a . backend .venv/bin 2>/dev/null | head -60; which python python3 uv
````
<details><summary>result, 9543 chars</summary>

````
== backend/app/email-templates/new_account.html
      3 {{ link }}
      1 {{ password }}
      5 {{ project_name }}
      1 {{ username }}
 {{ project_name }} - New account {{ project_name }} Welcome to {{ project_name }} ! Hi, Your account has been successfully created and is ready to use. These are your credentials: Username {{ username }} Password {{ password }} Get started by signing in to your dashboard: &#8202;&#8202;&#8202; Go to Dashboard &#8202;&#8202;&#8202;&#8203; Or copy and paste this link into your browser: {{ link }} For security reasons, change your password after your first sign in. © 2026 {{ project_name }} . All rights reserved. 
== backend/app/email-templates/reset_password.html
      3 {{ link }}
      5 {{ project_name }}
      1 {{ username }}
      1 {{ valid_hours }}
 {{ project_name }} - Password recovery {{ project_name }} Reset your password Hi {{ username }} , We&#x27;ve received a request to reset the password for your {{ project_name }} account. Choose a new one by clicking the button below: &#8202;&#8202;&#8202; Reset password &#8202;&#8202;&#8202;&#8203; Or copy and paste this link into your browser: {{ link }} This link will expire in {{ valid_hours }} hours. If you didn&#x27;t request a password recovery, you can safely ignore this email. © 2026 {{ project_name }} . All rights reserved. 
== backend/app/email-templates/test_email.html
      1 {{ email }}
      5 {{ project_name }}
 {{ project_name }} - Test email {{ project_name }} Test email Hi, This is a test email from {{ project_name }} . If you&#x27;re reading it, email delivery is configured correctly. Sent to {{ email }} If you weren&#x27;t expecting this email, you can safely ignore it. © 2026 {{ project_name }} . All rights reserved. 
./development.md:17:uv run bash scripts/prestart.sh
./development.md:60:docker compose run --rm backend bash scripts/prestart.sh
./development.md:90:The `compose.deploy.yml` file contains the deployment-specific settings, including HTTPS and automatic certificate handling. It is explicitly combined with `compose.yml` when deploying the application.
./.github/workflows/test-backend.yml:35:        run: uv run bash scripts/prestart.sh
./.github/workflows/deploy-docker-compose.yml:22:      SECRET_KEY: ${{ secrets.SECRET_KEY }}
./.github/workflows/deploy-docker-compose.yml:24:      FIRST_SUPERUSER_PASSWORD: ${{ secrets.FIRST_SUPERUSER_PASSWORD }}
./.github/workflows/deploy-docker-compose.yml:27:      SMTP_PASSWORD: ${{ secrets.SMTP_PASSW
... [7043 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; grep -A1 -E '^name = "(uvicorn|httptools|starlette|fastapi|emails|h11)"$' uv.lock; python -c "import uvicorn,sys;print(uvicorn.__version__)"; python -c "import httptools; print(1)"; python -c "import fastapi,emails"; uv cache dir; cat .fastapicloudignore
````
<details><summary>result, 737 chars</summary>

````
name = "emails"
version = "1.1.3"
--
name = "fastapi"
version = "0.165.0"
--
name = "h11"
version = "0.16.0"
--
name = "httptools"
version = "0.8.0"
--
name = "starlette"
version = "1.10.0"
--
name = "uvicorn"
version = "0.49.0"
0.54.0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import httptools; print(1)
    ^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'httptools'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import fastapi,emails
ModuleNotFoundError: No module named 'fastapi'
warning: The `UV_NATIVE_TLS` environment variable is deprecated and will be removed in a future release. Use `UV_SYSTEM_CERTS` instead.
/root/.cache/uv
.env
!backend/app/frontend/
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; export PYTHONDONTWRITEBYTECODE=1; UV_PROJECT_ENVIRONMENT=/tmp/judgevenv uv sync --frozen --package app --no-install-workspace 2>&1 | tail -5; which postgres pg_ctl; ls /usr/lib/postgresql; git status --short
````
<details><summary>result, 98 chars</summary>

````
 + uvicorn==0.49.0
 + uvloop==0.22.1
 + watchfiles==1.2.0
 + websockets==16.0
 + zizmor==1.33.1
16
````
</details>

I've read the code for all 48 statements. Now I'm running the app against a throwaway database in `/tmp` to test the doubtful ones, mainly the recovery-email preview.


**9. Bash** 
````
mkdir -p /tmp/judge && cd /tmp/judge && cat > run.sh <<'EOF'
export PYTHONDONTWRITEBYTECODE=1 PATH=/tmp/judgevenv/bin:$PATH
B=/usr/lib/postgresql/16/bin
mkdir -p /tmp/judge/pg; 
if [ $(id -u) = 0 ]; then chown postgres /tmp/judge/pg; chmod 755 /tmp/judge; AS="runuser -u postgres --"; else AS=; fi
$AS $B/initdb -D /tmp/judge/pg/d -A trust -U postgres >/dev/null && $AS $B/pg_ctl -D /tmp/judge/pg/d -o "-p 55432 -k /tmp/judge/pg -c listen_addresses=127.0.0.1" -l /tmp/judge/pg/log start >/dev/null
export DATABASE_URL=postgresql://postgres:x@127.0.0.1:55432/postgres SECRET_KEY=s3cr3t-key-for-judging-0123456789abcdef FIRST_SUPERUSER=admin@example.com FIRST_SUPERUSER_PASSWORD=adminpass123 PROJECT_NAME=Demo FASTAPI_ENV= SMTP_HOST=127.0.0.1 SMTP_PORT=1 SMTP_TLS=false EMAILS_FROM_EMAIL=a@example.com
cd /work/full-stack-fastapi-template/backend
PYTHONPATH=. bash scripts/prestart.sh >/tmp/judge/pre.log 2>&1; echo prestart $?
alembic check 2>&1 | tail -3
PYTHONPATH=. uvicorn app.main:app --port 8765 >/tmp/judge/uv.log 2>&1 &
UP=$!; sleep 4
python -I /tmp/judge/t.py
kill $UP
grep -iE "Invalid HTTP|RuntimeError" /tmp/judge/uv.log | head
$AS $B/pg_ctl -D /tmp/judge/pg/d stop >/dev/null
EOF
cat > t.py <<'EOF'
import httpx
c=httpx.Client(base_url="http://127.0.0.1:8765/api/v1")
def tok(u,p): return c.post("/login/access-token",data={"username":u,"password":p})
A={"Authorization":"Bearer "+tok("admin@example.com","adminpass123").json()["access_token"]}
def show(n,r): print(n,r.status_code,r.text[:150])
try: show("preview",c.post("/password-recovery-html-content/admin@example.com",headers=A))
except Exception as e: print("preview",repr(e))
show("signup",c.post("/users/signup",json={"email":"u@example.com","password":"password123"}))
U={"Authorization":"Bearer "+tok("u@example.com","password123").json()["access_token"]}
show("user signup other",c.post("/users/signup",headers=U,json={"email":"v@example.com","password":"password123"}))
show("recover known",c.post("/password-recovery/u@example.com"))
show("recover unknown",c.post("/password-recovery/zz@example.com"))
EOF
bash run.sh
````
<details><summary>result, 4433 chars</summary>

````
prestart 0
    from app.models import SQLModel  # noqa
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'app'
Traceback (most recent call last):
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpx/_transports/default.py", line 101, in map_httpcore_exceptions
    yield
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpx/_transports/default.py", line 250, in handle_request
    resp = self._pool.handle_request(req)
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_sync/connection_pool.py", line 256, in handle_request
    raise exc from None
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_sync/connection_pool.py", line 236, in handle_request
    response = connection.handle_request(
        pool_request.request
    )
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_sync/connection.py", line 101, in handle_request
    raise exc
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_sync/connection.py", line 78, in handle_request
    stream = self._connect(request)
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_sync/connection.py", line 124, in _connect
    stream = self._network_backend.connect_tcp(**kwargs)
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_backends/sync.py", line 207, in connect_tcp
    with map_exceptions(exc_map):
         ~~~~~~~~~~~~~~^^^^^^^^^
  File "/root/.local/share/uv/python/cpython-3.14.6-linux-x86_64-gnu/lib/python3.14/contextlib.py", line 162, in __exit__
    self.gen.throw(value)
    ~~~~~~~~~~~~~~^^^^^^^
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpcore/_exceptions.py", line 14, in map_exceptions
    raise to_exc(exc) from exc
httpcore.ConnectError: [Errno 111] Connection refused

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/tmp/judge/t.py", line 4, in <module>
    A={"Authorization":"Bearer "+tok("admin@example.com","adminpass123").json()["access_token"]}
                                 ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/judge/t.py", line 3, in tok
    def tok(u,p): return c.post("/login/access-token",data={"username":u,"password":p})
                         ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/tmp/judgevenv/lib/python3.14/site-packages/httpx/_client.py", line 1144, in post
    return self.request(
           ~~~~~~~~~~~~^
        "POST",
        ^^^^^^^
    ...<11 lines>...
        exten
... [1933 more characters]
````
</details>

**10. Bash** 
````
cd /tmp/judge && rm -rf pg app && cp -r /work/full-stack-fastapi-template/backend app && mkdir -p app/app/frontend && echo hi > app/app/frontend/index.html && sed -i 's#cd /work/full-stack-fastapi-template/backend#cd /tmp/judge/app; export PYTHONPATH=.#' run.sh && bash run.sh; cd /work/full-stack-fastapi-template; git status --short
````
<details><summary>result, 953 chars</summary>

````
prestart 0
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.defaults
INFO  [alembic.runtime.plugins] setting up autogenerate plugin alembic.autogenerate.comments
No new upgrade operations detected.
preview RemoteProtocolError('Server disconnected without sending a response.')
signup 200 {"email":"u@example.com","is_active":true,"is_superuser":false,"full_name":null,"id":"df1517c8-0eaa-4f9f-bc78-12b5160bc318","created_at":"2026-12-30T1
user signup other 200 {"email":"v@example.com","is_active":true,"is_superuser":false,"full_name":null,"id":"f5ce6d03-be0a-4729-ab26-9d23b6239d7b","created_at":"2026-12-30T1
recover known 200 {"message":"If that email is registered, we sent a password recovery link"}
recover unknown 200 {"message":"If that email is registered, we sent a password recovery link"}
    raise RuntimeError("Invalid HTTP header name.")  # pragma: full coverage
RuntimeError: Invalid HTTP header name.
````
</details>

**11. Bash** 
````
mkdir -p /work/handoff && cat > /tmp/judge/w.py <<'EOF'
import json
A="backend/app/"; R=A+"api/routes/"
E={
1:R+"login.py:213 refuses sign-in for an inactive account; "+A+"api/deps.py:41-45 reloads the account on every authenticated request and rejects inactive ones.",
2:A+"utils.py:267 builds {FRONTEND_HOST}/reset-password?token=...; compose.deploy.yml:49 (backend environment) sets FRONTEND_HOST to https://DOMAIN.",
3:R+"users.py:381-390 returns count of all accounts with the list.",
4:R+"login.py:267-268 rejects the reset for an inactive account.",
5:R+"users.py:563-566 refuses deleting oneself by id; users.py:476-479 refuses DELETE /me for administrators.",
6:R+"users.py:376,385 and "+R+"items.py:86,96,105 use limit=100 and order by created_at descending, for both lists.",
7:R+"items.py:176-177 deletes the row and commits; there is no soft delete or restore.",
8:"compose.yml:34-47 and compose.deploy.yml (adminer labels, Host adminer.DOMAIN over https) publish the stock adminer image with no preset login, so it asks for the database sign-in. The sign-in page itself is the image's behaviour, not repository code.",
9:R+"login.py:240-252 returns the same message either way; a failing mail server does not change it (checked by running with an unreachable SMTP host).",
10:A+"models.py:100-105 UserUpdate has email, full_name, password, is_active, is_superuser; "+R+"users.py:521-550 applies them. Aside: this path has no minimum password length.",
11:R+"login.py:299-301 sets a response header named 'subject:' (colon included). Uvicorn with httptools, as installed here, raises 'RuntimeError: Invalid HTTP header name', so the administrator gets no response (reproduced: client saw 'Server disconnected'). Separately, for a deactivated account the link would be refused (login.py:267-268). Nothing is sent, as stated.",
12:A+"models.py:93-96 UserRegister: email and password required, full_name optional; "+R+"users.py:485-498 needs no sign-in.",
13:A+"core/config.py:378-381 emails_enabled needs SMTP_HOST and EMAILS_FROM_EMAIL; "+R+"users.py:408 skips mail otherwise, and signup never sends.",
14:A+"core/config.py:393-396 warns in development and raises otherwise.",
15:A+"core/config.py:376 sets 48 hours; "+A+"utils.py:274 passes it as valid_hours, and email-templates/reset_password.html shows 'This link will expire in {{ valid_hours }} hours'.",
16:A+"models.py:81-90 UserCreate has email, password, full_name, is_active, is_superuser; "+R+"users.py:393-407 (administrators only).",
17:A+"core/config.py:344 sets 8 days; "+R+"login.py:215-219 puts it in the token's exp, which deps.py:32-40 enforces.",
18:R+"utils.py:11-26 (POST /utils/test-email/, administrators only) sends to any valid address given.",
19:A+"models.py:90,95,115,194 require 8 to 128 characters for admin create, signup, own change and reset.",
20:R+"users.py:420-439 saves name and address at once, with no confirmation step.",
21:A+"models.py:138-145 title has min_length=1, description is optional; "
... [4287 more characters]
````
<details><summary>result, 62 chars</summary>

````
48
50:      FRONTEND_HOST: https://${DOMAIN:?Variable not set}
````
</details>

The line numbers in my draft came from a concatenated listing, so most are offset. I'll correct them against the individual files.


**12. Bash** 
````
cd /tmp/judge && python -I - <<'EOF'
s=open('w.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
L='login.py'
for a,b in [('login.py:213','login.py:35'),('login.py:267-268','login.py:89-90'),('login.py:240-252','login.py:62-74'),('login.py:299-301','login.py:121-123'),('login.py:231-252','login.py:53-74'),('login.py:255-275','login.py:77-97'),('login.py:201-210','login.py:23-32'),('login.py:211-212','login.py:33-34'),('login.py:215-219','login.py:37-41'),
('users.py:381-390','users.py:42-51'),('users.py:563-566','users.py:224-227'),('users.py:476-479','users.py:137-140'),('users.py:376,385','users.py:37,46'),('users.py:521-550','users.py:182-211'),('users.py:408-416','users.py:69-77'),('users.py:408 ','users.py:69 '),('users.py:393-407','users.py:54-68'),('users.py:420-439','users.py:81-100'),('users.py:480-481','users.py:141-142'),('users.py:485-498','users.py:146-159'),('users.py:371-375, 501-515, 521-525, 553','users.py:32-36, 162-176, 182-186, 214'),('users.py:393-395','users.py:54-56'),('users.py:376 and','users.py:37 and'),
('items.py:86,96,105','items.py:15,25,34'),('items.py:176-177','items.py:105-106'),('items.py:126-137','items.py:55-66'),('items.py:156-157','items.py:85-86'),('items.py:133','items.py:62'),('items.py:92-98','items.py:21-27'),('items.py:86 take','items.py:15 take'),('private.py:24-39','private.py:23-38'),
('models.py:100-105','models.py:32-37'),('models.py:93-96','models.py:25-28'),('models.py:81-90','models.py:13-22'),('models.py:90,95,115,194','models.py:22,27,47,126'),('models.py:108-110','models.py:40-42'),('models.py:138-145','models.py:70-77'),('models.py:82,85,94,96,101,104,109,110,139,140,150,151','models.py:14,17,26,28,33,36,41,42,71,72,82,83'),('models.py:123,158-159','models.py:55,90-91'),('models.py:149-151','models.py:81-83'),
('utils.py:267','utils.py:73'),('utils.py:274','utils.py:80'),('utils.py:286-294','utils.py:92-100'),
('config.py:378-381','config.py:59-62'),('config.py:393-396','config.py:74-77'),('config.py:376','config.py:57'),('config.py:344','config.py:25'),('config.py:341','config.py:22'),
('security.py:9-14,24-27','security.py:11-16,35-36'),('security.py:17-21','security.py:22-26'),('main.py:514','main.py:35'),('main.py:500-504','main.py:21-25'),('main.py:506-512','main.py:27-33'),('prestart.sh:5','prestart.sh:7'),('compose.deploy.yml:49','compose.deploy.yml:50')]:
    r(a,b)
open('w.py','w').write(s)
EOF
python -I w.py && python -I - <<'EOF'
import json,re,glob
R='/work/full-stack-fastapi-template/'
def find(n,ctx):
    if n=='utils.py': return R+('backend/app/api/routes/utils.py' if ctx else 'backend/app/utils.py')
    m={'login.py':'api/routes/','users.py':'api/routes/','items.py':'api/routes/','private.py':'api/routes/','deps.py':'api/','models.py':'','config.py':'core/','db.py':'core/','security.py':'core/','crud.py':'','main.py':''}
    if n in m: return R+'backend/app/'+m[n]+n
    return R+('backend/scripts/' if n=='prestart.sh' else '')+n
for d in json.load(
... [416 more characters]
````
<details><summary>result, 4289 chars</summary>

````
1 login.py 35 | elif not user.is_active:
1 deps.py 41-45 | user = session.get(User, token_data.sub)
2 utils.py 73 | link = f"{settings.FRONTEND_HOST}/reset-password?token={token}"
2 compose.deploy.yml 50 | FRONTEND_HOST: https://${DOMAIN:?Variable not set}
3 users.py 42-51 | count_statement = select(func.count()).select_from(User)
4 login.py 89-90 | elif not user.is_active:
5 users.py 224-227 | if user == current_user:
5 users.py 137-140 | if current_user.is_superuser:
6 users.py 37,46 | def read_users(session: SessionDep, skip: int = 0, limit: int = 100) -
6 items.py 15,25,34 | session: SessionDep, current_user: CurrentUser, skip: int = 0, limit: 
7 items.py 105-106 | session.delete(item)
8 compose.yml 34-47 | adminer:
9 login.py 62-74 | if user:
10 models.py 32-37 | class UserUpdate(SQLModel):
10 users.py 182-211 | @router.patch(
11 login.py 121-123 | return HTMLResponse(
11 login.py 89-90 | elif not user.is_active:
12 models.py 25-28 | class UserRegister(SQLModel):
12 users.py 146-159 | @router.post("/signup", response_model=UserPublic)
13 config.py 59-62 | @computed_field  # type: ignore[prop-decorator]
13 users.py 69 | if settings.emails_enabled and user_in.email:
14 config.py 74-77 | if self.FASTAPI_ENV == "development":
15 config.py 57 | EMAIL_RESET_TOKEN_EXPIRE_HOURS: int = 48
15 utils.py 80 | "valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS,
16 models.py 13-22 | class UserBase(SQLModel):
16 users.py 54-68 | @router.post(
17 config.py 25 | ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8
17 login.py 37-41 | access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_
17 deps.py 32-40 | payload = jwt.decode(
18 utils.py 11-26 | @router.post(
19 models.py 22,27,47,126 | password: str = Field(min_length=8, max_length=128)
20 users.py 81-100 | @router.patch("/me", response_model=UserPublic)
21 models.py 70-77 | class ItemBase(SQLModel):
21 items.py 55-66 | @router.post("/", response_model=ItemPublic)
22 items.py 85-86 | update_dict = item_in.model_dump(exclude_unset=True)
23 login.py 53-74 | @router.post("/password-recovery/{email}")
24 models.py 14,17,26,28,33,36,41,42,71,72,82,83 | email: EmailStr = Field(unique=True, index=True, max_length=255)
25 main.py 35 | app.include_router(api_router, prefix=settings.API_V1_STR)
25 config.py 22 | API_V1_STR: str = "/api/v1"
26 db.py 24-33 | user = session.exec(
27 models.py 40-42 | class UserUpdateMe(SQLModel):
28 main.py 21-25 | app = FastAPI(
29 login.py 77-97 | @router.post("/reset-password/")
... [1789 more characters]
````
</details>

I checked all 48 statements: 46 are true, 2 are false and none are unclear. The verdicts are in `/work/handoff/judge.json`, and I changed nothing in the repository.

**False**
- **11, administrators can see the recovery email:** the endpoint sets a response header named `subject:`, with a colon in the name (`backend/app/api/routes/login.py:121-123`). On a real server this raises `Invalid HTTP header name`, and the administrator gets no response at all. I reproduced this against a throwaway database. Separately, the link for a deactivated account would be refused.
- **38, other users can't create accounts:** they can't through the administrator route, but a signed-in ordinary user can create more accounts through `/users/signup` (`backend/app/api/routes/users.py:146-159`). Listing, changing, deleting and looking up others are refused. This clashes with "Anybody can create an account", so the sentence probably needs rewording rather than the code.

**Wrong level**
- **44:** it mixes a decision (look up the account on every request) with a rule (deactivating or deleting takes effect at once). Deactivation is already stated in `product/general.md`.

**Limits of the check**
- **8:** that Adminer asks for the database sign-in comes from the stock image, not from code in this repository.
- **41:** I didn't run the migrations against old data.
- **47:** the email templates' text and placeholders match their sources, but I didn't re-run the export.

**Noticed outside these statements**
- **Reading items:** any signed-in user can read any item by its ID, because `items.py` has no owner check on that route.
- **Item count:** an ordinary user's item list reports the total number of everybody's items.
- **Password length:** when an administrator changes an account, there is no 8-character minimum.
