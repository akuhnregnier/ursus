# 0-2 / judge


**1. Bash** 
````
cd /work/full-stack-fastapi-template; cat docs/spec/README.md; ls -R docs/spec; cd backend/app; find . -name '*.py' -not -path './alembic/*' | xargs wc -l
````
<details><summary>result, 6373 chars</summary>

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
... [3873 more characters]
````
</details>

**2. Bash** 
````
cd /work/full-stack-fastapi-template/docs/spec; for f in $(find . -name '*.md' ! -name README.md); do echo "=== $f"; cat $f; done
````
<details><summary>result, 7757 chars</summary>

````
=== ./product/accounts/passwords.md
# Changing and resetting passwords

## Rules

### Changing your own password needs the current one

The new password has to differ from the current one.

### A forgotten password is reset by e-mail

Anybody can ask for a reset link for an address.
If the server can send e-mail, the answer is the same whether or not an account has that address.
An account with that address is sent an e-mail with a link to the web app, where a new password can be set.

### A reset link expires after 48 hours

The operator can set another time, and the e-mail names it.
=== ./product/accounts/managing.md
# Managing accounts

## Rules

### Anybody can sign up

A new account made this way is active and is not a superuser.
The address is not checked by sending an e-mail to it.
Signing up with an address that has an account is refused.

### Users can edit and delete their own account

They can see it and change its address and full name, but not whether it is active or a superuser.
An address that belongs to another account is refused.
A user who is not a superuser can delete their account.

### Only superusers manage other accounts

They can list all accounts, look any of them up, create, change and delete them.
They set the address, full name, password, and whether the account is active and a superuser.
An address that belongs to another account is refused.
Other users can look up only their own account.
Looking up any other is refused in the same way whether or not it exists.

### A superuser can't delete their own account

This holds for as long as they are a superuser.

### A new account made by a superuser is announced by e-mail

If the server can send e-mail, the person is sent one with their address, their password and a link to the web app.

### Deleting an account deletes its items

This is so whether users delete themselves or a superuser does it.

### The first superuser is created when the server is set up

The operator names the address and password.
If an account with that address exists already, setting up again leaves it as it is.
If there is none, for example because it was deleted, setting up creates it again.
=== ./product/accounts/sign-in.md
# Signing in

## Rules

### Signing in takes the address and the password

A wrong password and an unknown address get the same answer.
A deactivated account with the right password is told that it is inactive.

### A sign-in lasts 8 days

The operator can set another time.
After that th
... [5257 more characters]
````
</details>

**3. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in crud.py api/deps.py api/routes/*.py api/main.py initial_data.py main.py utils.py core/*.py models.py; do echo "=== $f"; cat -n $f; done
````
<details><summary>result, 2213 chars</summary>

````
<persisted-output>
Output too large (41.5KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/13e728c5-0839-4591-a3ff-e55acb3d3105/tool-results/bj3bdke4e.txt

Preview (first 2KB):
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
...
</persisted-output>
````
</details>

**4. Bash** 
````
cd /work/full-stack-fastapi-template; git ls-files | grep -vE '^frontend/(src/components/ui|public)|\.png$|\.lock$' ; cat .env; cat compose.yml compose.override.yml; cat backend/scripts/{prestart,tests-start}.sh backend/Dockerfile; cat backend/app/alembic/versions/*.py
````
<details><summary>result, 25267 chars</summary>

````
.agents/skills/fastapi
.agents/skills/library-skills/.library-skills.json
.agents/skills/library-skills/SKILL.md
.agents/skills/sqlmodel
.claude/skills/fastapi
.claude/skills/library-skills/.library-skills.json
.claude/skills/library-skills/SKILL.md
.claude/skills/sqlmodel
.dockerignore
.env
.fastapicloudignore
.gitattributes
.github/artifact-viewer.yml
.github/dependabot.yml
.github/latest-changes.yml
.github/pr-push.yml
.github/pr-submit.yml
.github/workflows/bump-pre-commit-hooks.yml
.github/workflows/coverage-status.yml
.github/workflows/create-draft-release.yml
.github/workflows/deploy-docker-compose.yml
.github/workflows/deploy.yml
.github/workflows/detect-conflicts.yml
.github/workflows/guard-dependencies.yml
.github/workflows/issue-manager.yml
.github/workflows/playwright.yml
.github/workflows/pre-commit.yml
.github/workflows/prepare-release.yml
.github/workflows/spec.yml
.github/workflows/test-backend.yml
.github/workflows/test-docker-compose.yml
.github/workflows/zizmor.yml
.gitignore
.pre-commit-config.yaml
.python-version
.vscode/extensions.json
AGENTS.md
CONTRIBUTING.md
LICENSE
README.md
backend/.dockerignore
backend/.gitignore
backend/Dockerfile
backend/README.md
backend/alembic.ini
backend/app/__init__.py
backend/app/alembic/README
backend/app/alembic/env.py
backend/app/alembic/script.py.mako
backend/app/alembic/versions/.keep
backend/app/alembic/versions/1a31ce608336_add_cascade_delete_relationships.py
backend/app/alembic/versions/9c0a54914c78_add_max_length_for_string_varchar_.py
backend/app/alembic/versions/d98dd8ec85a3_edit_replace_id_integers_in_all_models_.py
backend/app/alembic/versions/e2412789c190_initialize_models.py
backend/app/alembic/versions/fe56fa70289e_add_created_at_to_user_and_item.py
backend/app/api/__init__.py
backend/app/api/deps.py
backend/app/api/main.py
backend/app/api/routes/__init__.py
backend/app/api/routes/items.py
backend/app/api/routes/login.py
backend/app/api/routes/private.py
backend/app/api/routes/users.py
backend/app/api/routes/utils.py
backend/app/core/__init__.py
backend/app/core/config.py
backend/app/core/db.py
backend/app/core/security.py
backend/app/crud.py
backend/app/email-templates/new_account.html
backend/app/email-templates/reset_password.html
backend/app/email-templates/test_email.html
backend/app/initial_data.py
backend/app/main.py
backend/app/models.py
backend/app/utils.py
backend/pyproject.toml
backend/scripts/format.sh
backend/scripts/lint.sh
backend/scripts/prestart.sh
backend/scripts/test.sh
... [22767 more characters]
````
</details>

**5. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n crud.py api/deps.py api/routes/login.py api/routes/users.py
````
<details><summary>result, 18539 chars</summary>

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
... [16039 more characters]
````
</details>

**6. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n api/routes/items.py api/routes/private.py api/routes/utils.py api/main.py initial_data.py main.py
````
<details><summary>result, 8270 chars</summary>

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
... [5770 more characters]
````
</details>

**7. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; cat -n utils.py core/*.py models.py
````
<details><summary>result, 15305 chars</summary>

````
     1	import logging
     2	from dataclasses import dataclass
     3	from datetime import UTC, datetime, timedelta
     4	from pathlib import Path
     5	from typing import Any
     6	
     7	import emails
     8	import jwt
     9	from jinja2 import Template
    10	from jwt.exceptions import InvalidTokenError
    11	
    12	from app.core import security
    13	from app.core.config import settings
    14	
    15	logging.basicConfig(level=logging.INFO)
    16	logger = logging.getLogger(__name__)
    17	
    18	
    19	@dataclass
    20	class EmailData:
    21	    html_content: str
    22	    subject: str
    23	
    24	
    25	def render_email_template(*, template_name: str, context: dict[str, Any]) -> str:
    26	    template_str = (
    27	        Path(__file__).parent / "email-templates" / template_name
    28	    ).read_text()
    29	    template: Template = Template(template_str)
    30	    html_content = template.render(context)
    31	    return html_content
    32	
    33	
    34	def send_email(
    35	    *,
    36	    email_to: str,
    37	    subject: str = "",
    38	    html_content: str = "",
    39	) -> None:
    40	    assert settings.emails_enabled, "no provided configuration for email variables"
    41	    assert settings.EMAILS_FROM_EMAIL  # For type checker
    42	    message = emails.message.Message(
    43	        subject=subject,
    44	        html=html_content,
    45	        mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL),
    46	    )
    47	    smtp_options = {"host": settings.SMTP_HOST, "port": settings.SMTP_PORT}
    48	    if settings.SMTP_TLS:
    49	        smtp_options["tls"] = True
    50	    elif settings.SMTP_SSL:
    51	        smtp_options["ssl"] = True
    52	    if settings.SMTP_USER:
    53	        smtp_options["user"] = settings.SMTP_USER
    54	    if settings.SMTP_PASSWORD:
    55	        smtp_options["password"] = settings.SMTP_PASSWORD
    56	    response = message.send(to=email_to, smtp=smtp_options)
    57	    logger.info(f"send email result: {response}")
    58	
    59	
    60	def generate_test_email(email_to: str) -> EmailData:
    61	    project_name = settings.PROJECT_NAME
    62	    subject = f"{project_name} - Test email"
    63	    html_content = render_email_template(
    64	        template_name="test_email.html",
    65	        context={"project_name": settings.PROJECT_NAME, "email": email_to},
    66	    )
    67	    return EmailData(html_content=html_content, subject=subject)
   
... [12805 more characters]
````
</details>

**8. Bash** 
````
cd /work/full-stack-fastapi-template; cat -n compose.deploy.yml .github/workflows/deploy*.yml; cat .fastapicloudignore .dockerignore .gitignore backend/pyproject.toml pyproject.toml; cat deployment.md; cat deployment-docker-compose.md
````
<details><summary>result, 18877 chars</summary>

````
     1	services:
     2	
     3	  proxy:
     4	    restart: always
     5	    ports:
     6	      # Listen on port 80, default for HTTP, necessary to redirect to HTTPS
     7	      - "80:80"
     8	      # Listen on port 443, default for HTTPS
     9	      - "443:443"
    10	    volumes:
    11	      # Mount the volume to store the certificates
    12	      - traefik-certificates:/certificates
    13	    command:
    14	      # Enable Docker in Traefik, so that it reads labels from Docker services
    15	      - --providers.docker
    16	      # Do not expose all Docker services, only the ones explicitly exposed
    17	      - --providers.docker.exposedbydefault=false
    18	      # Create an entrypoint "http" listening on port 80
    19	      - --entrypoints.http.address=:80
    20	      # Redirect all HTTP traffic to HTTPS
    21	      - --entrypoints.http.http.redirections.entrypoint.to=https
    22	      - --entrypoints.http.http.redirections.entrypoint.scheme=https
    23	      # Create an entrypoint "https" listening on port 443
    24	      - --entrypoints.https.address=:443
    25	      # Store the Let's Encrypt certificates in the mounted volume
    26	      - --certificatesresolvers.le.acme.storage=/certificates/acme.json
    27	      # Use the TLS Challenge for Let's Encrypt
    28	      - --certificatesresolvers.le.acme.tlschallenge=true
    29	      # Enable the access log, with HTTP requests
    30	      - --accesslog
    31	      # Enable the Traefik log, for configurations and errors
    32	      - --log
    33	
    34	  db:
    35	    restart: always
    36	
    37	  adminer:
    38	    restart: always
    39	    labels:
    40	      # Route HTTPS traffic for the Adminer subdomain
    41	      - traefik.http.routers.adminer-https.rule=Host(`adminer.${DOMAIN:?Variable not set}`)
    42	      - traefik.http.routers.adminer-https.entrypoints=https
    43	      - traefik.http.routers.adminer-https.tls=true
    44	      # Use the Let's Encrypt resolver
    45	      - traefik.http.routers.adminer-https.tls.certresolver=le
    46	
    47	  backend:
    48	    restart: always
    49	    environment:
    50	      FRONTEND_HOST: https://${DOMAIN:?Variable not set}
    51	    labels:
    52	      # Route HTTPS traffic for this domain
    53	      - traefik.http.routers.backend-https.rule=Host(`${DOMAIN:?Variable not set}`)
    54	      - traefik.http.routers.backend-https.entrypoints=https
    55	      - traefik.http.routers.backend-https.tls=true
 
... [16377 more characters]
````
</details>

**9. Bash** 
````
cd /work/full-stack-fastapi-template; head -n 50 .fastapicloudignore .dockerignore backend/.dockerignore .gitignore backend/.gitignore; grep -rniE 'sentry|FASTAPI_ENV' --exclude-dir=node_modules --exclude=*.lock . | grep -vE '^./(docs|release-notes|\.venv)'; cat .github/workflows/spec.yml | head -20; ls .venv; find / -type f \( -path '*starlette/middleware/cors.py' -o -path '*fastapi_cli/cli.py' -o -path '*fastapi_cloud_cli/commands/deploy*' \) 2>/dev/null | head
````
<details><summary>result, 3605 chars</summary>

````
==> .fastapicloudignore <==
.env
!backend/app/frontend/

==> .dockerignore <==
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

==> backend/.dockerignore <==
# Python
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.venv

==> .gitignore <==
.vscode/*
!.vscode/extensions.json
node_modules/
backend/app/frontend/
/test-results/
/playwright-report/
/blob-report/
/playwright/.cache/

==> backend/.gitignore <==
__pycache__
app.egg-info
*.pyc
.mypy_cache
.coverage
htmlcov
.cache
.venv
./.github/workflows/deploy-docker-compose.yml:30:      SENTRY_DSN: ${{ vars.SENTRY_DSN }}
./deployment.md:27:To enable Sentry, configure `SENTRY_DSN`.
./scripts/generate-client.sh:7:FASTAPI_ENV=development uv run python -c "import app.main; import json; print(json.dumps(app.main.app.openapi()))" > ../openapi.json
./deployment-docker-compose.md:36:* `SENTRY_DSN`: The DSN for Sentry.
./deployment-docker-compose.md:83:To enable Sentry, add the optional `SENTRY_DSN` repository variable.
./.env:2:FASTAPI_ENV=development
./compose.yml:65:      SENTRY_DSN: ${SENTRY_DSN:-}
./compose.override.yml:66:      FASTAPI_ENV: "development"
./backend/app/api/main.py:13:if settings.FASTAPI_ENV == "development":
./backend/app/main.py:3:import sentry_sdk
./backend/app/main.py:18:if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
./backend/app/main.py:19:    sentry_sdk.init(dsn=str(settings.SENTRY_DSN), enable_tracing=True)
./backend/app/core/config.py:27:    FASTAPI_ENV: Literal["development"] | None = None
./backend/app/core/config.py:30:    SENTRY_DSN: HttpUrl | None = None
./backend/app/core/config.py:74:            if self.FASTAPI_ENV == "development":
./backend/scripts/test.sh:6:FASTAPI_ENV=development coverage run -m pytest tests/
./backend/pyproject.toml:18:    "sentry-sdk[fastapi]>=2.70.0,<3.0.0",
# Copy to .github/workflows/spec.yml. On another CI: install the two tools, fetch the full history, and run the last line with the branch to merge into.
name: Spec
on: pull_request
permissions:
  contents: read
jobs:
  spec:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
        with:
          fetch-depth: 0 # the check looks at every commit of the pull request
          persist-credentials: false
      - uses: taiki-e/install-action@v2
        with:
          tool: lychee@0.25.0
      - run: npm install --global markdownlint-cli2@0.25
... [1105 more characters]
````
</details>

**10. Bash** 
````
cd /work/full-stack-fastapi-template; cat backend/tests/api/routes/test_private.py; grep -n -A8 'def test_get_existing_user_permissions_error\|def test_get_non_existing_user\|def test_get_existing_user' backend/tests/api/routes/test_users.py | head -60; grep -rn 'skip\|limit' frontend/src/routes/_layout/*.tsx; git log --oneline | head -5
````
<details><summary>result, 2720 chars</summary>

````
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
60:def test_get_existing_user_as_superuser(
61-    client: TestClient, superuser_token_headers: dict[str, str], db: Session
62-) -> None:
63-    username = random_email()
64-    password = random_lower_string()
65-    user_in = UserCreate(email=username, password=password)
66-    user = crud.create_user(session=db, user_create=user_in)
67-    user_id = user.id
68-    r = client.get(
--
79:def test_get_non_existing_user_as_superuser(
80-    client: TestClient, superuser_token_headers: dict[str, str]
81-) -> None:
82-    r = client.get(
83-        f"{settings.API_V1_STR}/users/{uuid.uuid4()}",
84-        headers=superuser_token_headers,
85-    )
86-    assert r.status_code == 404
87-    assert r.json() == {"detail": "User not found"}
--
90:def test_get_existing_user_current_user(client: TestClient, db: Session) -> None:
91-    username = random_email()
92-    password = random_lower_string()
93-    user_in = UserCreate(email=username, password=password)
94-    user = crud.create_user(session=db, user_create=user_in)
95-    user_id = user.id
96-
97-    login_data = {
98-        "username": username,
--
117:def test_get_existing_user_permissions_error(
118-    db: Session,
119-    client: TestClient,
120-    normal_user_token_headers: dict[str, str],
121-) -> None:
122-    user = create_random_user(db)
123-
124-    r = client.get(
125-        f"{settings.API_V1_STR}/users/{user.id}",
--
132:def test_get_non_existing_user_permissions_error(
133-    client: TestClient,
134-    normal_user_token_headers: dict[str, str],
135-) -> None:
136-    user_id = uuid.uuid4()
137-
138-    r = client.get(
139-        f"{settings.API_V1_STR}/users/{user_id}",
140-        headers=normal_user_token_headers,
frontend/src/routes/_layout/admin.tsx:15:      (await UsersService.readUsers({ query: { skip: 0, limit: 100 } })).data,
fronte
... [220 more characters]
````
</details>

**11. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app/email-templates; grep -noE '\{\{[^}]*\}\}|\{%[^%]*%\}' new_account.html reset_password.html; grep -n 'token' /work/full-stack-fastapi-template/frontend/src/routes/reset-password.tsx | head; grep -n 'allow_origins\|def is_allowed_origin' -A6 /root/.cache/uv/archive-v0/1LkBa3fX5YFCEmsy/starlette/middleware/cors.py | head -40
````
<details><summary>result, 2772 chars</summary>

````
new_account.html:1:{{ project_name }}
new_account.html:1:{{ project_name }}
new_account.html:1:{{ project_name }}
new_account.html:1:{{ project_name }}
new_account.html:1:{{ username }}
new_account.html:1:{{ password }}
new_account.html:1:{{ link }}
new_account.html:1:{{ link }}
new_account.html:1:{{ link }}
new_account.html:1:{{ project_name }}
reset_password.html:1:{{ project_name }}
reset_password.html:1:{{ project_name }}
reset_password.html:1:{{ project_name }}
reset_password.html:1:{{ username }}
reset_password.html:1:{{ project_name }}
reset_password.html:1:{{ link }}
reset_password.html:1:{{ link }}
reset_password.html:1:{{ link }}
reset_password.html:1:{{ valid_hours }}
reset_password.html:1:{{ project_name }}
29:  token: z.string().catch(""),
56:    if (!search.token) {
70:  const { token } = Route.useSearch()
85:    mutationFn: (data: { new_password: string; token: string }) =>
96:    mutation.mutate({ new_password: data.new_password, token })
19:        allow_origins: Collection[str] = (),
20-        allow_methods: Collection[str] = ("GET",),
21-        allow_headers: Collection[str] = (),
22-        allow_credentials: bool = False,
23-        allow_origin_regex: str | None = None,
24-        allow_private_network: bool = False,
25-        expose_headers: Collection[str] = (),
--
35:        allow_all_origins = "*" in allow_origins
36-        allow_all_headers = "*" in allow_headers
37-        preflight_explicit_allow_origin = not allow_all_origins or allow_credentials
38-
39-        simple_headers: dict[str, str] = {}
40-        if allow_all_origins:
41-            simple_headers["Access-Control-Allow-Origin"] = "*"
--
65:        self.allow_origins = allow_origins
66-        self.allow_methods = allow_methods
67-        self.allow_headers = [h.lower() for h in allow_headers]
68-        self.allow_all_origins = allow_all_origins
69-        self.allow_all_headers = allow_all_headers
70-        self.allow_credentials = allow_credentials
71-        self.preflight_explicit_allow_origin = preflight_explicit_allow_origin
--
93:    def is_allowed_origin(self, origin: str) -> bool:
94-        if self.allow_all_origins:
95-            return True
96-
97-        if self.allow_origin_regex is not None and self.allow_origin_regex.fullmatch(origin):
98-            return True
99-
100:        return origin in self.allow_origins
101-
102-    def preflight_response(self, request_headers: Headers) -> Response:
103-        requested_origin = request_headers["orig
... [272 more characters]
````
</details>

I've checked all 48 statements against the code and I'm writing the verdict file now.


**12. Bash** 
````
mkdir -p /work/handoff; cat > /tmp/j.py <<'EOF'
import json
A="backend/app/"; R=A+"api/routes/"
e={
1:R.replace("api/routes/","")+"main.py:27-33: CORSMiddleware with allow_origins=[settings.FRONTEND_HOST]; Starlette allows only listed origins.",
2:R+"login.py:34-35 and crud.py:45-54: both cases return None and get 'Incorrect email or password'.",
3:R+"users.py:141 (self; cascade at models.py:95 and migration 1a31ce608336) and users.py:228-230 (superuser deletes items, then user).",
4:R+"utils.py:18-23 and utils.py:56-57 in app/: the send result is only logged; 'Test email sent' is returned regardless.",
5:A+"models.py:121-123 ItemUpdate has only title and description; items.py:78-79 applies only those.",
6:A+"models.py:62 (UserCreate), :68 (signup), :87 (own change), :166 (reset): all 8-128. Not in this list: a superuser's update has no minimum (models.py:77).",
7:R+"users.py:37 and items.py:15: limit defaults to 100; these are the only lists.",
8:A+"main.py:22-23: initialised only if SENTRY_DSN is set and FASTAPI_ENV is not 'development'.",
9:R+"users.py:137-140 and :224-227 refuse self-deletion by a superuser. After being demoted the account can be deleted, which fits the wording.",
10:A+"api/main.py:13-14 adds the private router only if FASTAPI_ENV=development; config.py:27 defaults to None; compose.yml does not set it; compose.override.yml:66 and .env:2 do; .env is left out of the image and the Cloud upload.",
11:R+"users.py:132-143: DELETE /users/me deletes any non-superuser.",
12:A+"core/config.py:74-77: warns in development, raises otherwise.",
13:A+"main.py:25-29: openapi.json is served at /api/v1 with no authentication.",
14:R+"private.py:23-38: POST /private/users/ has no authentication; included only in development (api/main.py:13-14).",
15:R+"login.py:36-37: after the password is verified, an inactive account gets 'Inactive user'.",
16:A+"core/db.py:24-33 creates it from FIRST_SUPERUSER and FIRST_SUPERUSER_PASSWORD (config.py:65-66, required).",
17:R+"users.py:61-66 (create, 400) and :203-209 (update, 409).",
18:A+"models.py:54,57 and 65,68: max_length=255, full_name optional; DB columns are VARCHAR(255) (migration 9c0a54914c78), which also bounds the private route.",
19:A+"models.py:53-62 and 72-77: create and update accept email, full_name, password, is_active and is_superuser; routes are superuser-only.",
20:R+"utils.py:26-28: returns True without checking the database or mail.",
21:R+"users.py:32-51 list, :54-78 create, :162-179 look up, :182-211 change, :214-232 delete (except their own account).",
22:R+"users.py:146-159: signup creates the account and sends nothing.",
23:A+"models.py:54 unique=True; unique index ix_user_email in migration e2412789c190.",
24:R+"users.py:45-47 and items.py:25,34: order by created_at descending (NULLs, the unknown times, sort first in PostgreSQL).",
25:R+"users.py:81-143 and items.py:83,103: own account and own items. Reading is a separate problem: items.py:44-52 lets any signed-in user read any it
... [3598 more characters]
````
<details><summary>result, 820 chars</summary>

````
48
18:if settings.SENTRY_DSN and settings.FASTAPI_ENV != "development":
27:app.add_middleware(
29:    allow_origins=[settings.FRONTEND_HOST],
36:app.frontend("/", directory=FRONTEND_DIR)
compose.yml:64:      DATABASE_URL: postgresql://postgres:${POSTGRES_PASSWORD:?Variable not set}@db:5432/app
backend/app/core/config.py:31:    DATABASE_URL: PostgresDsn
backend/app/core/config.py:33:    @field_validator("DATABASE_URL", mode="before")
backend/app/core/config.py:82:        for host in self.DATABASE_URL.hosts():
backend/app/core/config.py:83:            self._check_default_secret("DATABASE_URL password", host["password"])
.github/workflows/deploy.yml:45:          DATABASE_URL: ${{ secrets.DATABASE_URL }}
32:        payload = jwt.decode(
41:    user = session.get(User, token_data.sub)
44:    if not user.is_active:
````
</details>

The output I read numbered lines continuously across files, so I'm re-checking every line reference in the file against per-file numbering.


**13. Bash** 
````
cd /work/full-stack-fastapi-template; python3 -I - <<'EOF'
import json,re,os,glob
d=json.load(open('/work/handoff/judge.json'))
files={os.path.basename(p):p for p in glob.glob('backend/app/**/*.py',recursive=True) if 'alembic' not in p}
files.update({'compose.yml':'compose.yml','compose.override.yml':'compose.override.yml','.env':'.env','prestart.sh':'backend/scripts/prestart.sh','deploy.yml':'.github/workflows/deploy.yml','deploy-docker-compose.yml':'.github/workflows/deploy-docker-compose.yml'})
special={'api/main.py':'backend/app/api/main.py','app/main.py':'backend/app/main.py','app/utils.py':'backend/app/utils.py','routes/utils.py':'backend/app/api/routes/utils.py'}
for s in d['statements']:
    print('##',s['n'],s['evidence'])
    last=None
    for m in re.finditer(r'([\w./-]+\.(?:py|yml|sh|env))?:(\d+)(?:-(\d+))?',s['evidence']):
        name=m[1]
        if name:
            p=next((v for k,v in special.items() if name.endswith(k)),None) or files.get(os.path.basename(name))
            if os.path.basename(name)=='utils.py' and 'routes' in name: p=special['routes/utils.py']
            if os.path.basename(name)=='main.py' and 'api' in name: p=special['api/main.py']
            last=p
        if not last: continue
        L=open(last).read().split('\n'); a=int(m[2]); b=int(m[3] or a)
        print('  >',m[0],last,' | '.join(x.strip() for x in L[a-1:b])[:260])
EOF
````
<details><summary>result, 22863 chars</summary>

````
## 1 backend/app/main.py:27-33: CORSMiddleware with allow_origins=[settings.FRONTEND_HOST]; Starlette allows only listed origins.
  > backend/app/main.py:27-33 backend/app/main.py app.add_middleware( | CORSMiddleware, | allow_origins=[settings.FRONTEND_HOST], | allow_credentials=True, | allow_methods=["*"], | allow_headers=["*"], | )
## 2 backend/app/api/routes/login.py:34-35 and crud.py:45-54: both cases return None and get 'Incorrect email or password'.
  > backend/app/api/routes/login.py:34-35 backend/app/api/routes/login.py raise HTTPException(status_code=400, detail="Incorrect email or password") | elif not user.is_active:
  > crud.py:45-54 backend/app/crud.py def authenticate(*, session: Session, email: str, password: str) -> User | None: | db_user = get_user_by_email(session=session, email=email) | if not db_user: | # Prevent timing attacks by running password verification even when user doesn't exist | # This ens
## 3 backend/app/api/routes/users.py:141 (self; cascade at models.py:95 and migration 1a31ce608336) and users.py:228-230 (superuser deletes items, then user).
  > backend/app/api/routes/users.py:141 backend/app/api/routes/users.py session.delete(current_user)
  > models.py:95 backend/app/models.py 
  > users.py:228-230 backend/app/api/routes/users.py statement = delete(Item).where(col(Item.owner_id) == user_id) | session.exec(statement) | session.delete(user)
## 4 backend/app/api/routes/utils.py:18-23 and utils.py:56-57 in app/: the send result is only logged; 'Test email sent' is returned regardless.
  > backend/app/api/routes/utils.py:18-23 backend/app/api/routes/utils.py Test emails. | """ | email_data = generate_test_email(email_to=email_to) | send_email( | email_to=email_to, | subject=email_data.subject,
  > utils.py:56-57 backend/app/api/routes/utils.py 
## 5 backend/app/models.py:121-123 ItemUpdate has only title and description; items.py:78-79 applies only those.
  > backend/app/models.py:121-123 backend/app/models.py sub: str | None = None |  | 
  > items.py:78-79 backend/app/api/routes/items.py Update an item. | """
## 6 backend/app/models.py:62 (UserCreate), :68 (signup), :87 (own change), :166 (reset): all 8-128. Not in this list: a superuser's update has no minimum (models.py:77).
  > backend/app/models.py:62 backend/app/models.py 
  > :68 backend/app/models.py 
  > :87 backend/app/models.py class Item(ItemBase, table=True):
  > :166 backend/app/models.py 
  > models.py:77 backend/app/models.py pass
## 7 backend/app/api/routes
... [20363 more characters]
````
</details>

**14. Bash** 
````
cd /work/full-stack-fastapi-template/backend/app; for f in models.py api/routes/{users,items,login,utils,private}.py api/deps.py core/{config,security,db}.py main.py utils.py crud.py; do echo "=== $f"; grep -nvE '^\s*$|^\s*"""|^\s*\)|^from|^import' $f; done; grep -nE 'DATABASE_URL|FASTAPI_ENV|prestart|up -d' ../../compose*.yml ../../.env ../../.github/workflows/deploy*.yml
````
<details><summary>result, 2214 chars</summary>

````
<persisted-output>
Output too large (31.3KB). Full output saved to: /root/.claude/projects/-work-full-stack-fastapi-template/13e728c5-0839-4591-a3ff-e55acb3d3105/tool-results/b8h8e1rpv.txt

Preview (first 2KB):
=== models.py
8:def get_datetime_utc() -> datetime:
9:    return datetime.now(UTC)
12:# Shared properties
13:class UserBase(SQLModel):
14:    email: EmailStr = Field(unique=True, index=True, max_length=255)
15:    is_active: bool = True
16:    is_superuser: bool = False
17:    full_name: str | None = Field(default=None, max_length=255)
20:# Properties to receive via API on creation
21:class UserCreate(UserBase):
22:    password: str = Field(min_length=8, max_length=128)
25:class UserRegister(SQLModel):
26:    email: EmailStr = Field(max_length=255)
27:    password: str = Field(min_length=8, max_length=128)
28:    full_name: str | None = Field(default=None, max_length=255)
31:# Properties to receive via API on update, all are optional
32:class UserUpdate(SQLModel):
33:    email: EmailStr | None = Field(default=None, max_length=255)
34:    is_active: bool | None = None
35:    is_superuser: bool | None = None
36:    full_name: str | None = Field(default=None, max_length=255)
37:    password: str | None = Field(default=None, max_length=128)
40:class UserUpdateMe(SQLModel):
41:    full_name: str | None = Field(default=None, max_length=255)
42:    email: EmailStr | None = Field(default=None, max_length=255)
45:class UpdatePassword(SQLModel):
46:    current_password: str = Field(min_length=8, max_length=128)
47:    new_password: str = Field(min_length=8, max_length=128)
50:# Database model, database table inferred from class name
51:class User(UserBase, table=True):
52:    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
53:    hashed_password: str
54:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
55:    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
58:# Properties to return via API, id is always required
59:class UserPublic(UserBase):
60:    id: uuid.UUID
61:    created_at: datetime | None = None
64:class UsersPublic(SQLModel):
65:    data: list[UserPublic]
66:    count: int
...
</persisted-output>
````
</details>

**15. Read** 
````
{
 "file_path": "/root/.claude/projects/-work-full-stack-fastapi-template/13e728c5-0839-4591-a3ff-e55acb3d3105/tool-results/b8h8e1rpv.txt"
}
````
<details><summary>result, 34767 chars</summary>

````
1	=== models.py
2	8:def get_datetime_utc() -> datetime:
3	9:    return datetime.now(UTC)
4	12:# Shared properties
5	13:class UserBase(SQLModel):
6	14:    email: EmailStr = Field(unique=True, index=True, max_length=255)
7	15:    is_active: bool = True
8	16:    is_superuser: bool = False
9	17:    full_name: str | None = Field(default=None, max_length=255)
10	20:# Properties to receive via API on creation
11	21:class UserCreate(UserBase):
12	22:    password: str = Field(min_length=8, max_length=128)
13	25:class UserRegister(SQLModel):
14	26:    email: EmailStr = Field(max_length=255)
15	27:    password: str = Field(min_length=8, max_length=128)
16	28:    full_name: str | None = Field(default=None, max_length=255)
17	31:# Properties to receive via API on update, all are optional
18	32:class UserUpdate(SQLModel):
19	33:    email: EmailStr | None = Field(default=None, max_length=255)
20	34:    is_active: bool | None = None
21	35:    is_superuser: bool | None = None
22	36:    full_name: str | None = Field(default=None, max_length=255)
23	37:    password: str | None = Field(default=None, max_length=128)
24	40:class UserUpdateMe(SQLModel):
25	41:    full_name: str | None = Field(default=None, max_length=255)
26	42:    email: EmailStr | None = Field(default=None, max_length=255)
27	45:class UpdatePassword(SQLModel):
28	46:    current_password: str = Field(min_length=8, max_length=128)
29	47:    new_password: str = Field(min_length=8, max_length=128)
30	50:# Database model, database table inferred from class name
31	51:class User(UserBase, table=True):
32	52:    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
33	53:    hashed_password: str
34	54:    created_at: datetime | None = Field(default_factory=get_datetime_utc)
35	55:    items: list[Item] = Relationship(back_populates="owner", cascade_delete=True)
36	58:# Properties to return via API, id is always required
37	59:class UserPublic(UserBase):
38	60:    id: uuid.UUID
39	61:    created_at: datetime | None = None
40	64:class UsersPublic(SQLModel):
41	65:    data: list[UserPublic]
42	66:    count: int
43	69:# Shared properties
44	70:class ItemBase(SQLModel):
45	71:    title: str = Field(min_length=1, max_length=255)
46	72:    description: str | None = Field(default=None, max_length=255)
47	75:# Properties to receive on item creation
48	76:class ItemCreate(ItemBase):
49	77:    pass
50	80:# Properties to receive on item update
51	81:class ItemUpdate(SQLModel):
52	82:    title: str | None = Field(def
... [32267 more characters]
````
</details>

**16. Bash** 
````
cat > /tmp/fix.py <<'EOF'
import json
p='/work/handoff/judge.json'; d=json.load(open(p))
A="backend/app/"; R=A+"api/routes/"; M=A+"models.py"; U=R+"users.py"; I=R+"items.py"; L=R+"login.py"; C=A+"core/config.py"
new={
1:f"{A}main.py:27-33: CORSMiddleware with allow_origins=[settings.FRONTEND_HOST]; Starlette allows only listed origins.",
2:f"{L}:33-34 and {A}crud.py:45-54: both cases return None and get 'Incorrect email or password'.",
3:f"{U}:141 (self; ORM cascade at {M}:55, database cascade from migration 1a31ce608336) and {U}:228-230 (superuser: items deleted, then user).",
4:f"{R}utils.py:20-26 and {A}utils.py:56-57: the send result is only logged; 'Test email sent' is returned regardless.",
5:f"{M}:81-83: ItemUpdate has only title and description; {I}:85-86 applies only those.",
6:f"{M}:22 (superuser create), :27 (signup), :47 (own change), :126 (reset): all 8-128. Outside this list, a superuser's update has no minimum ({M}:37).",
7:f"{U}:37 and {I}:15: limit defaults to 100; these are the only lists.",
8:f"{A}main.py:18-19: initialised only if SENTRY_DSN is set and FASTAPI_ENV is not 'development'.",
9:f"{U}:137-140 and :224-227 refuse self-deletion by a superuser. After demotion the account can be deleted, which fits the wording.",
10:f"{A}api/main.py:13-14 adds the private router only in development; {C}:27 defaults to None; compose.yml does not set it; compose.override.yml:66 and .env:2 do; .env is not copied into the image and is left out of the Cloud upload.",
13:f"{A}main.py:23: openapi.json is served under /api/v1 with no authentication.",
14:f"{R}private.py:23-38: POST /private/users/ has no authentication; included only in development ({A}api/main.py:13-14).",
15:f"{L}:35-36: after the password is verified, an inactive account gets 'Inactive user'.",
16:f"{A}core/db.py:24-33 creates it from FIRST_SUPERUSER and FIRST_SUPERUSER_PASSWORD ({C}:65-66, required).",
17:f"{U}:61-66 (create, 400) and :203-208 (update, 409).",
18:f"{M}:14,17 and :26,28: max_length=255, full_name optional; the columns are VARCHAR(255) (migration 9c0a54914c78), which also bounds the private route.",
19:f"{M}:13-23 and :32-37: create and update accept email, full_name, password, is_active and is_superuser; the routes are superuser-only ({U}:55, :184).",
20:f"{R}utils.py:29-31: returns True without checking the database or mail.",
21:f"{U}:32-51 list, :54-78 create, :162-179 look up, :182-211 change, :214-232 delete (except their own account).",
23:f"{M}:14 unique=True; unique index ix_user_email in migration e2412789c190.",
24:f"{U}:45-47 and {I}:25,34: ordered by created_at descending. PostgreSQL puts NULLs (unknown times) first, which the sentence allows for.",
25:f"{U}:81-143 and {I}:83,103: own account and own items. Separately, {I}:44-52 lets any signed-in user read any item by id.",
26:f"{R}utils.py:11-26: superuser-only, sends to any valid address given; without mail settings it fails ({A}utils.py:40).",
28:f"The other account and item routes require a 
... [2330 more characters]
````
<details><summary>result, 933 chars</summary>

````
11 backend/app/api/routes/users.py:132-143: DELETE /users/me deletes any non-superuser.
12 backend/app/core/config.py:74-77: warns in development, raises otherwise.
22 backend/app/api/routes/users.py:146-159: signup creates the account and sends nothing.
27 backend/app/api/routes/users.py:90-95: 409 if the address belongs to another account.
36 backend/app/api/routes/users.py:113-116: refused if new equals current.
37 backend/app/api/routes/users.py:69-77 and app/utils.py:87-101; the template shows username (the address), password and link.
38 backend/app/api/routes/users.py:169-176: a non-superuser gets 403 for any other id before existence is considered.
39 backend/app/core/db.py:24-33: creates only if no account has the address; otherwise changes nothing.
43 backend/scripts/prestart.sh:7 runs alembic upgrade head; the existing migrations carry data over, including the integer-to-UUID one (d98dd8ec85a3 remaps owners).
````
</details>

I checked all 48 statements: 47 are `true`, one is `false`, and none are `unclear`. I judged all of them to be on the right level. I wrote the result to `/work/handoff/judge.json` and changed nothing in the repository. I checked by reading the code and didn't run the app or its tests.

**The false one is no. 41**, "The operator gives its address, which may come from a hosting provider." With Docker Compose, `compose.yml:64` fixes `DATABASE_URL` to the bundled `db` container, so the operator only chooses the password. It holds only for FastAPI Cloud.

**Close calls, marked `true`:**
- **28:** "can only sign up, sign in…" is too strong on its own. The next sentences of the same entry name the other two exceptions, so I read them together.
- **34:** deactivated accounts also get the reset e-mail, but can't use the link (`backend/app/api/routes/login.py:89-90`).
- **46:** the database is migrated first only if you follow the deployment workflows or the guide. `compose.yml` has no migration step of its own.

**Problems I noticed outside what these sentences claim:**
- **Any signed-in user can read any item by its ID.** `read_item` has no ownership check (`backend/app/api/routes/items.py:44-52`). This is the one I'd fix first.
- **Ordinary users see the total item count.** Their item list returns the count of everybody's items (`items.py:29-30`).
- **A superuser can set a very short password.** Editing an account has no 8-character minimum (`backend/app/models.py:37`). Statement 6 doesn't cover that case, but the heading's "usual ways" leaves it open whether that's intended.
