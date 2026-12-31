# 0-1 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; cat docs/spec/product/*.md docs/spec/technical/*.md; git ls-files | grep -v '^frontend/src/components/ui' 
````
<details><summary>result, 22241 chars</summary>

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
... [19741 more characters]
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
cd /work/full-stack-fastapi-template/backend; cat -n app/core/*.py app/crud.py app/models.py app/utils.py app/main.py app/initial_data.py
````
<details><summary>result, 20017 chars</summary>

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
... [17517 more characters]
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n .env .dockerignore backend/.dockerignore .fastapicloudignore backend/Dockerfile backend/scripts/prestart.sh compose*.yml; cat -n backend/app/alembic/versions/*.py
````
<details><summary>result, 24876 chars</summary>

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
    19	.git
    20	**/__pycache__
    21	**/.venv
    22	backend/htmlcov
    23	frontend/blob-report
    24	frontend/dist
    25	frontend/node_modules
    26	frontend/playwright-report
    27	frontend/test-results
    28	node_modules
    29	# Python
    30	__pycache__
    31	app.egg-info
    32	*.pyc
    33	.mypy_cache
    34	.coverage
    35	htmlcov
    36	.venv
    37	.env
    38	!backend/app/frontend/
    39	FROM oven/bun:1 AS frontend-build
    40	
    41	WORKDIR /app
    42	
    43	COPY package.json bun.lock /app/
    44	COPY frontend/package.json /app/frontend/
    45	
    46	WORKDIR /app/frontend
    47	
    48	RUN bun install
    49	
    50	COPY ./frontend /app/frontend
    51	
    52	ARG VITE_API_URL=
    53	
    54	RUN bun run build
    55	
    56	
    57	FROM python:3.14
    58	
    59	ENV PYTHONUNBUFFERED=1
    60	
    61	# Install uv
    62	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#installing-uv
    63	COPY --from=ghcr.io/astral-sh/uv:0.9.26 /uv /uvx /bin/
    64	
    65	# Compile bytecode
    66	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#compiling-bytecode
    67	ENV UV_COMPILE_BYTECODE=1
    68	
    69	# uv Cache
    70	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#caching
    71	ENV UV_LINK_MODE=copy
    72	
    73	WORKDIR /app/
    74	
    75	# Place executables in the environment at the front of the path
    76	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#using-the-environment
    77	ENV PATH="/app/.venv/bin:$PATH"
    78	
    79	# Install dependencies
    80	# Ref: https://docs.astral.sh/uv/guides/integration/docker/#intermediate-layers
    81	RUN --mount=type=cache,target=/root/.cache/uv \
    82	    --mount=type=bind,source=uv.lock,target=uv.lock \
    83	    --mount=type=bind,source=pyproject.toml,target=pyproject.toml \
    84	    uv sync --frozen --no-install-workspace --package app
    85	
    86	COPY ./backend
... [22376 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n packages/react-email/package.json packages/react-email/emails/new_account.tsx .github/workflows/deploy*.yml .pre-commit-config.yaml scripts/generate-client.sh frontend/openapi-ts.config.ts; cat backend/app/email-templates/new_account.html; cat -n backend/pyproject.toml; grep -rn "fastapi\[\|fastapicloudignore\|dockerignore" --include=*.md . | head -20; git log --oneline | head
````
<details><summary>result, 19985 chars</summary>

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
... [17485 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n .github/workflows/pre-commit.yml; ls -d .venv backend/.venv node_modules 2>/dev/null; which uv python python3 bun; python3 --version; grep -nE -A1 '^name = "(sentry-sdk|bcrypt|pwdlib|emails|fastapi-cloud-cli|uvicorn|h11|httptools|starlette|fastapi)"$' uv.lock; grep -rnE "Service\.(recoverPasswordHtmlContent|readUsers)" frontend/src | head
````
<details><summary>result, 5335 chars</summary>

````
     1	name: pre-commit
     2	
     3	on:
     4	  pull_request:
     5	permissions: {}
     6	
     7	env:
     8	  CAN_PUSH: ${{ github.event.pull_request.head.repo.full_name == github.repository && github.actor != 'dependabot[bot]' }}
     9	
    10	jobs:
    11	  pre-commit:
    12	    runs-on: ubuntu-latest
    13	    permissions:
    14	      contents: read
    15	      id-token: write
    16	    timeout-minutes: 5
    17	    steps:
    18	      - name: Dump GitHub context
    19	        env:
    20	          GITHUB_CONTEXT: ${{ toJson(github) }}
    21	        run: echo "$GITHUB_CONTEXT"
    22	      - uses: actions/checkout@v7.0.1
    23	        name: Checkout PR for own repo
    24	        if: env.CAN_PUSH == 'true'
    25	        with:
    26	          # To be able to commit it needs to fetch the head of the branch, not the
    27	          # merge commit
    28	          ref: ${{ github.head_ref }}
    29	          # And it needs the full history to be able to compute diffs
    30	          fetch-depth: 0
    31	          persist-credentials: false
    32	      # pre-commit lite ci needs the default checkout configs to work
    33	      - uses: actions/checkout@v7.0.1
    34	        name: Checkout PR for fork
    35	        if: env.CAN_PUSH == 'false'
    36	        with:
    37	        # To be able to commit it needs the head branch of the PR, the remote one
    38	          ref: ${{ github.event.pull_request.head.sha }}
    39	          fetch-depth: 0
    40	          persist-credentials: false
    41	      - uses: oven-sh/setup-bun@v2.2.0
    42	        with:
    43	          bun-version: 1.3.12
    44	      - name: Set up Python
    45	        uses: actions/setup-python@v7.1.0
    46	        with:
    47	          python-version-file: .python-version
    48	      - name: Setup uv
    49	        uses: astral-sh/setup-uv@v10.4.0
    50	        with:
    51	          version: "latest-known"
    52	          cache-dependency-glob: |
    53	            requirements**.txt
    54	            pyproject.toml
    55	            uv.lock
    56	      - name: Install backend dependencies
    57	        run: uv sync --all-packages
    58	      - name: Install frontend dependencies
    59	        run: bun ci
    60	      - name: Run prek - pre-commit
    61	        id: precommit
    62	        run: uv run prek run --from-ref origin/${GITHUB_BASE_REF} --to-ref HEAD --show-diff-on-failure
    63	        continue-on-error: true
    64	      - name: Check for
... [2835 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template; export UV_PROJECT_ENVIRONMENT=/tmp/judgevenv; uv sync --frozen --no-install-workspace --package app 2>&1 | tail -3; git status --porcelain; which pg_ctl postgres docker; ls /usr/lib/postgresql
````
<details><summary>result, 77 chars</summary>

````
 + watchfiles==1.2.0
 + websockets==16.0
 + zizmor==1.33.1
/usr/bin/docker
16
````
</details>

**8. Bash** 
````
rm -rf /tmp/judge && mkdir -p /tmp/judge/pg && cp -r /work/full-stack-fastapi-template/backend /tmp/judge/backend && mkdir -p /tmp/judge/backend/app/frontend && echo ok > /tmp/judge/backend/app/frontend/index.html
chown postgres /tmp/judge/pg; chmod 755 /tmp/judge; B=/usr/lib/postgresql/16/bin
su postgres -c "$B/initdb -D /tmp/judge/pg/d -A trust >/dev/null && $B/pg_ctl -D /tmp/judge/pg/d -o '-p 55432 -k /tmp/judge/pg' -l /tmp/judge/pg/log start >/dev/null && $B/createdb -h /tmp/judge/pg -p 55432 app"
cat > /tmp/judge/env.sh <<'E'
export PATH=/tmp/judgevenv/bin:$PATH PYTHONPATH=/tmp/judge/backend PROJECT_NAME=P SECRET_KEY=s3cret-s3cret-s3cret-s3cret-s3cret FIRST_SUPERUSER=admin@example.com FIRST_SUPERUSER_PASSWORD=adminpass123 DATABASE_URL=postgresql://postgres:x@127.0.0.1:55432/app SMTP_HOST=127.0.0.1 SMTP_PORT=1 EMAILS_FROM_EMAIL=info@example.com
E
. /tmp/judge/env.sh; cd /tmp/judge/backend; python -V; bash scripts/prestart.sh >/dev/null 2>&1; echo prestart $?
echo "--- short pw, existing admin"; FIRST_SUPERUSER_PASSWORD=abc python app/initial_data.py; echo exit $?
(uvicorn app.main:app --port 8765 > /tmp/judge/server.log 2>&1 &); sleep 3
A=http://127.0.0.1:8765/api/v1
T=$(curl -s $A/login/access-token -d username=admin@example.com -d password=adminpass123 | python -c 'import sys,json;print(json.load(sys.stdin)["access_token"])')
echo "--- reset html"; curl -s -o /dev/null -w '%{http_code}\n' -X POST -H "Authorization: Bearer $T" $A/password-recovery-html-content/admin@example.com
echo "--- slash"; curl -s -w ' %{http_code}\n' -H 'content-type: application/json' $A/users/signup -d '{"email":"a/b@example.com","password":"password123"}'
curl -s -w ' %{http_code}\n' -X POST -H "Authorization: Bearer $T" $A/password-recovery-html-content/a%2Fb@example.com
echo "--- recovery known/unknown, mail down"; for e in admin@example.com no@example.com; do curl -s -w ' %{http_code}\n' -X POST $A/password-recovery/$e; done
echo "--- bcrypt long"; python - <<'E'
import bcrypt
from pwdlib.hashers.bcrypt import BcryptHasher
from pwdlib import PasswordHash
h=bcrypt.hashpw(b"a"*72,bcrypt.gensalt()).decode()
try: print(PasswordHash((BcryptHasher(),)).verify_and_update("a"*100,h))
except Exception as e: print(type(e).__name__,e)
E
python - <<'E'
import sentry_sdk
sentry_sdk.init(dsn="http://k@127.0.0.1:1/1", enable_tracing=True)
o=sentry_sdk.get_client().options; print("sentry",sentry_sdk.VERSION,o["traces_sample_rate"])
E
grep -iE "error|header" /tmp/judge/server.log | head
````
<details><summary>result, 931 chars</summary>

````
Python 3.14.6
prestart 0
--- short pw, existing admin
INFO:__main__:Creating initial data
INFO:__main__:Initial data created
exit 0
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sys,json;print(json.load(sys.stdin)["access_token"])
                          ~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^
KeyError: 'access_token'
--- reset html
403
--- slash
{"detail":"The user with this email already exists in the system"} 400
Internal Server Error 500
--- recovery known/unknown, mail down
{"message":"If that email is registered, we sent a password recovery link"} 200
{"message":"If that email is registered, we sent a password recovery link"} 200
--- bcrypt long
HashVerificationError Password verification failed.
sentry 2.77.0 1.0
ERROR:    [Errno 98] error while attempting to bind on address ('127.0.0.1', 8765): address already in use
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

I'm testing the doubtful statements against a throwaway copy of the server. Port 8765 was already taken, so those request results came from another process, and I'm rerunning them on a free port.


**9. Bash** 
````
. /tmp/judge/env.sh; cd /tmp/judge/backend; P=$(python -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1])')
uvicorn app.main:app --port $P > /tmp/judge/server.log 2>&1 & SP=$!; sleep 4
A=http://127.0.0.1:$P/api/v1
T=$(curl -s $A/login/access-token -d username=admin@example.com -d password=adminpass123 | python -c 'import sys,json;print(json.load(sys.stdin)["access_token"])')
echo "--- reset html"; curl -s -o /dev/null -w '%{http_code}\n' -X POST -H "Authorization: Bearer $T" $A/password-recovery-html-content/admin@example.com
echo "--- slash"; curl -s -w ' %{http_code}\n' -H 'content-type: application/json' $A/users/signup -d '{"email":"c/d@example.com","password":"password123"}'
curl -s -w ' %{http_code}\n' -X POST -H "Authorization: Bearer $T" $A/password-recovery-html-content/c%2Fd@example.com
echo "--- recovery"; for e in admin@example.com no@example.com; do curl -s -w ' %{http_code}\n' -X POST $A/password-recovery/$e; done
echo "--- bcrypt long sign-in"
curl -s -o /dev/null -H 'content-type: application/json' $A/users/signup -d '{"email":"old@example.com","password":"password123"}'
H=$(python -c 'import bcrypt;print(bcrypt.hashpw(b"a"*72,bcrypt.gensalt()).decode())')
psql -h /tmp/judge/pg -p 55432 -U postgres app -qc "update \"user\" set hashed_password='$H' where email='old@example.com'"
curl -s -w ' %{http_code}\n' $A/login/access-token -d username=old@example.com -d password=$(python -c 'print("a"*80)')
curl -s -o /dev/null -w '72: %{http_code}\n' $A/login/access-token -d username=old@example.com -d password=$(python -c 'print("a"*72)')
kill $SP; grep -E "Error|header" server.log | tail -8
S=/tmp/judgevenv/lib/python3.14/site-packages; grep -nE "ignore|hidden|\.env" $S/fastapi_cloud_cli/commands/deploy.py | head -30; ls $S/fastapi_cloud_cli/utils; grep -n "def send\b\|fail_silently" $S/emails/backend/smtp/backend.py | head
````
<details><summary>result, 1113 chars</summary>

````
--- reset html
000
--- slash
{"email":"c/d@example.com","is_active":true,"is_superuser":false,"full_name":null,"id":"21ef605a-c2c9-4e9e-8a57-572339e6f0c5","created_at":"2026-12-30T17:35:12.976298Z"} 200
{"detail":"Not Found"} 404
--- recovery
{"message":"If that email is registered, we sent a password recovery link"} 200
{"message":"If that email is registered, we sent a password recovery link"} 200
--- bcrypt long sign-in
Internal Server Error 500
72: 200
grep: server.log: No such file or directory
grep: /tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/deploy.py: No such file or directory
__init__.py
api.py
apps.py
auth.py
cli.py
config.py
dates.py
env.py
errors.py
execution.py
progress_file.py
sentry.py
version_check.py
33:    def __init__(self, ssl: bool = False, fail_silently: bool = True,
53:        self.fail_silently = fail_silently
73:                    if self.fail_silently:
101:            if not self.fail_silently:
105:            if not self.fail_silently:
131:        if response and not self.fail_silently:
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**10. Bash** 
````
cd /tmp/judge; grep -E "Error|header" server.log | tail -12; S=/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli; grep -rnE "ignore|rignore|hidden|\.env\b" $S/cli.py $S/commands 2>/dev/null| head -30; grep -rln "fastapicloudignore" $S
````
<details><summary>result, 4126 chars</summary>

````
  File "/tmp/judgevenv/lib/python3.14/site-packages/uvicorn/middleware/proxy_headers.py", line 62, in __call__
    await self.simple_response(scope, receive, send, request_headers=headers)
    await send({"type": "http.response.start", "status": self.status_code, "headers": self.raw_headers})
    raise RuntimeError("Invalid HTTP header name.")  # pragma: full coverage
RuntimeError: Invalid HTTP header name.
INFO:     127.0.0.1:52098 - "POST /api/v1/login/access-token HTTP/1.1" 500 Internal Server Error
ValueError: password cannot be longer than 72 bytes, truncate manually if necessary (e.g. my_password[:72])
  File "/tmp/judgevenv/lib/python3.14/site-packages/uvicorn/middleware/proxy_headers.py", line 62, in __call__
    await self.simple_response(scope, receive, send, request_headers=headers)
    raise HashVerificationError() from e
pwdlib.exceptions.HashVerificationError: Password verification failed.
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/cli.py:14:from .commands.env import env_app
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/tokens/list.py:43:    table.add_column("ID", no_wrap=True, overflow="ignore")
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/apps/list.py:71:    table.add_column("ID", no_wrap=True, overflow="ignore")
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/list.py:10:from fastapi_cloud_cli.commands.env._shared import (
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/delete.py:9:from fastapi_cloud_cli.commands.env._shared import _get_environment_variables
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/delete.py:14:from fastapi_cloud_cli.utils.env import validate_environment_variable_name
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/__init__.py:3:from fastapi_cloud_cli.commands.env.delete import delete
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/__init__.py:4:from fastapi_cloud_cli.commands.env.get import get_variable
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/__init__.py:5:from fastapi_cloud_cli.commands.env.list import list_variables
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/__init__.py:6:from fastapi_cloud_cli.commands.env.set import set
/tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/env/get.py:10:from fastapi_cloud_cli.commands.env._share
... [1626 more characters]
````
</details>

**11. Bash** 
````
. /tmp/judge/env.sh; cd /tmp/judge/backend
sed -n 50,75p /tmp/judgevenv/lib/python3.14/site-packages/fastapi_cloud_cli/commands/deploy/archive.py
cat > /tmp/judge/smtp.py <<'E'
import socketserver
class H(socketserver.StreamRequestHandler):
    def handle(s):
        s.wfile.write(b"220 x\r\n")
        data=False
        for l in s.rfile:
            if data:
                if l==b".\r\n": data=False; s.wfile.write(b"250 ok\r\n")
                continue
            c=l[:4].upper()
            if c==b"DATA": data=True; s.wfile.write(b"354 go\r\n")
            elif c==b"QUIT": s.wfile.write(b"221 bye\r\n"); return
            else: s.wfile.write(b"250 ok\r\n")
socketserver.ThreadingTCPServer(("127.0.0.1",0),H).__class__
srv=socketserver.ThreadingTCPServer(("127.0.0.1",0),H)
print(srv.server_address[1],flush=True); srv.serve_forever()
E
python /tmp/judge/smtp.py > /tmp/judge/smtp.port & S=$!; sleep 1; export SMTP_PORT=$(cat /tmp/judge/smtp.port) SMTP_TLS=False
P=$(python -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1])')
uvicorn app.main:app --port $P > /tmp/judge/server2.log 2>&1 & SP=$!; sleep 4; A=http://127.0.0.1:$P/api/v1
curl -s -w ' %{http_code}\n' -H 'content-type: application/json' $A/users/signup -d '{"email":"jos\u00e9@example.com","password":"password123"}'
for e in jos%C3%A9@example.com nob%C3%B3dy@example.com admin@example.com; do echo -n "$e "; curl -s -w ' %{http_code}\n' -X POST $A/password-recovery/$e; done
kill $SP $S; grep -E "^[A-Za-z]*Error|send email" /tmp/judge/server2.log | cut -c1-200 | head
rm -rf /tmp/judge/fe; mkdir /tmp/judge/fe; cd /work/full-stack-fastapi-template; cp -r package.json bun.lock packages frontend backend /tmp/judge/fe/; cd /tmp/judge/fe && bun install --frozen-lockfile >/dev/null 2>&1; echo install $?; cp -r backend/app/email-templates /tmp/judge/orig; cd packages/react-email && bun run export >/dev/null 2>&1; echo export $?; diff <(ls /tmp/judge/orig) <(ls ../../backend/app/email-templates); for f in /tmp/judge/orig/*; do cmp -s $f ../../backend/app/email-templates/$(basename $f) && echo same $(basename $f) || echo DIFF $(basename $f); done
````
<details><summary>result, 1536 chars</summary>

````
def _should_exclude_entry(path: Path) -> bool:
    parts_to_exclude = [
        ".venv",
        "__pycache__",
        ".mypy_cache",
        ".pytest_cache",
        ".git",
        ".gitignore",
        ".fastapicloudignore",
    ]

    if any(part in path.parts for part in parts_to_exclude):
        return True

    if path.suffix == ".pyc":
        return True

    if path.name == ".env" or path.name.startswith(".env."):
        return True

    return False


def _rignore_walk(path: Path) -> rignore.Walker:
    return rignore.walk(
{"email":"josé@example.com","is_active":true,"is_superuser":false,"full_name":null,"id":"ef12805a-113f-4bd3-9130-132d6bc918db","created_at":"2026-12-30T17:35:32.962289Z"} 200
jos%C3%A9@example.com Internal Server Error 500
nob%C3%B3dy@example.com {"message":"If that email is registered, we sent a password recovery link"} 200
admin@example.com {"message":"If that email is registered, we sent a password recovery link"} 200
UnicodeEncodeError: 'ascii' codec can't encode character '\xe9' in position 12: ordinal not in range(128)
INFO:app.utils:send email result: <emails.backend.SMTPResponse status_code=250 status_text=b'ok'>
[1]-  Terminated              python /tmp/judge/smtp.py > /tmp/judge/smtp.port
[2]+  Terminated              uvicorn app.main:app --port $P > /tmp/judge/server2.log 2>&1  (wd: /tmp/judge/backend)
(wd now: /tmp/judge/fe)
install 0
export 0
same new_account.html
same reset_password.html
same test_email.html
Shell cwd was reset to /work/full-stack-fastapi-template
````
</details>

**12. Bash** 
````
. /tmp/judge/env.sh; cd /tmp/judge/backend
P=$(python -c 'import socket;s=socket.socket();s.bind(("127.0.0.1",0));print(s.getsockname()[1])')
uvicorn app.main:app --port $P > /tmp/judge/server3.log 2>&1 & SP=$!; sleep 4; A=http://127.0.0.1:$P/api/v1
J='content-type: application/json'
tok(){ curl -s $A/login/access-token -d username=$1 -d password=$2 | python -c 'import sys,json;print(json.load(sys.stdin).get("access_token",""))'; }
curl -s -o /dev/null -w 'signup %{http_code}\n' -H "$J" $A/users/signup -d '{"email":"Cap@Example.COM","password":"password123"}'
curl -s -w ' %{http_code}\n' $A/login/access-token -d username=Cap@Example.COM -d password=password123 | cut -c1-80
AT=$(tok admin@example.com adminpass123); ID=$(curl -s -H "Authorization: Bearer $AT" -H "$J" $A/items/ -d '{"title":"admin secret"}' | python -c 'import sys,json;print(json.load(sys.stdin)["id"])')
UT=$(tok Cap@example.com password123); curl -s -w ' %{http_code}\n' -H "Authorization: Bearer $UT" $A/items/$ID; curl -s -w ' %{http_code}\n' -H "Authorization: Bearer $UT" $A/items/
kill $SP
su postgres -c "/usr/lib/postgresql/16/bin/pg_ctl -D /tmp/judge/pg/d stop" >/dev/null; cd /work/full-stack-fastapi-template; git status --porcelain
````
<details><summary>result, 266 chars</summary>

````
signup 200
{"detail":"Incorrect email or password"} 400
{"title":"admin secret","description":null,"id":"0f41a12b-7836-4652-a6c0-d4e7826acf7d","owner_id":"afdc8f44-93a3-4c30-8e52-ffd9d2990211","created_at":"2026-12-30T17:35:53.607961Z"} 200
{"data":[],"count":1} 200
````
</details>

**13. Bash** 
````
mkdir -p /work/handoff && python3 - <<'E'
import json
a="backend/app/"
u=a+"api/routes/users.py"; l=a+"api/routes/login.py"; i=a+"api/routes/items.py"; c=a+"core/config.py"
T=True
S={
1:("true",u+":46; "+i+":27,37: ordered by created_at descending. Rows with NULL created_at come first in PostgreSQL, which the sentence's qualification leaves open."),
2:("true",c+":51-55: an empty EMAILS_FROM_NAME is set to PROJECT_NAME."),
3:("false",a+"core/db.py:24-33: the password is validated (UserCreate, models.py:22) only when no account has the configured address. If one exists, a too short password is ignored and preparation succeeds (run: FIRST_SUPERUSER_PASSWORD=abc with existing admin, exit 0)."),
4:("false",l+":111: the response sets a header named 'subject:', which is not a legal header name. Under uvicorn the request fails with 'RuntimeError: Invalid HTTP header name' and no email is shown (run). Also: an address containing '/' can be signed up but gets 404 here ("+l+":89-94), and for a deactivated account the link is refused ("+l+":67-68)."),
5:("true",a+"models.py:19: a single boolean is_superuser separates the two kinds."),
6:("true",i+":33-40: a non-administrator's query filters on owner_id. The count at "+i+":31-32 is nevertheless the number of all items."),
7:("true",a+"models.py:37-42, "+u+":182-211, "+a+"crud.py:20-31: email, name, password, is_active and is_superuser can all be changed."),
8:("true",u+":182-211: PATCH /users/{id} on oneself sets a password with no current password and no difference check. It also has no minimum length (models.py:42)."),
9:("false",l+":40-49: send_email runs only for existing accounts. For an account with a non-ASCII local part (e.g. jos\u00e9@example.com) smtplib raises UnicodeEncodeError and the answer is 500, while an unknown address gets 200 (run against a local SMTP stub). ASCII addresses get the same answer."),
10:("false",c+":18,27: development mode is off unless set, and .env:2 sets it. But compose.yml:55-67 does not pass FASTAPI_ENV to the backend, so compose.yml + compose.deploy.yml run from a checkout (.github/workflows/deploy-docker-compose.yml:36-41) is not in development mode. Code run directly from backend/ does read .env."),
11:("true",a+"core/db.py:24-33: nothing is changed if an account has the configured address."),
12:("true",u+":76-95: name and email are saved at once, with no password or confirmation."),
13:("true",c+":68-77: a warning in development mode, ValueError otherwise."),
14:("true",c+":59-62: enabled when SMTP_HOST and EMAILS_FROM_EMAIL are both set."),
15:("true",u+":141-154: signup sends no message."),
16:("true",l+":31-52: no sign-in needed; the {email} path segment cannot contain '/'. Asking for an existing account can still end in 500 (email off: utils.py:40; non-ASCII address: see 9)."),
17:("true",a+"main.py:27-33: CORS allows only the origin FRONTEND_HOST."),
18:("true",c+":25, "+l+":15-20 (paths as in app/api/routes), "+a+"api/deps.py:32-40: tokens expire after 8 days 
... [4942 more characters]
````
<details><summary>result, 59 chars</summary>

````
Counter({'true': 41, 'false': 7}) [3, 4, 9, 10, 21, 44, 48]
````
</details>

I checked all 48 statements: 41 are true, 7 are false and none are unclear. The results are in `/work/handoff/judge.json`, and the repository is unchanged.

| # | Statement in short | What the code does instead |
|---|---|---|
| 4 | Administrators can see any account's reset email | The endpoint sets an invalid header name, `subject:` (`backend/app/api/routes/login.py:111`), so it fails on a real server. Addresses containing `/` also get 404, and the link is refused for deactivated accounts. |
| 9 | Same answer whether or not the address has an account | A registered address with a non-ASCII character before the `@` gets 500, while an unknown one gets 200. This reveals that the account exists. |
| 21 | A new account can sign in at once | Signing up as `Cap@Example.COM` and signing in with the same text is refused, because only the stored copy has its domain lower-cased. |
| 3 | A password of the wrong length makes preparation fail | It is ignored if the administrator account already exists. |
| 10 | `.env` puts anything run from a copy of the repository in development mode | The Docker Compose deployment runs from a checkout and is not in development mode. |
| 44 | Older bcrypt hashes are still accepted | Sign-in returns 500 if the password is over 72 bytes. |
| 48 | Existing accounts keep their password | This fails for the same accounts as 44. |

**Level:** only statement 36 (the Docker image and cloud upload leave `.env` out) seems misplaced. It describes how deployments are kept out of development mode, so it reads as a technical decision.

**Outside the statements:** any signed-in user can read any item by its ID (`backend/app/api/routes/items.py:47-55`); I confirmed this with a request. An ordinary user's item list also reports the count of everybody's items (`items.py:31-32`). You may want both fixed.

**How I checked:** I read the code, and for the doubtful cases ran a temporary copy of the server with its own database and a stand-in mail server.

**One slip during testing:** port 8765 was already in use by another process, and my first batch of test requests went to it. They were sign-in, sign-up and password-reset requests using made-up `example.com` addresses. The sign-in and sign-up were refused, but the reset request for `admin@example.com` may have made that server send a reset email. I reran the tests on a free port.
